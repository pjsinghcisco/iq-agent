require("dotenv").config();

const Framework = require("webex-node-bot-framework");
const webhook = require("webex-node-bot-framework/webhook");
const express = require("express");

const app = express();
app.use(express.json());

// CX Agent API endpoint
const CX_AGENT_API = process.env.CX_AGENT_API || "http://localhost:8501/api/chat";

// Framework configuration - use BOTTOKEN (matches .env)
const config = {
  token: process.env.BOTTOKEN,
  webhookUrl: process.env.WEBHOOKURL,
  messageFormat: "markdown",
};

// Initialize framework
console.log("Starting CX Knowledge Base Bot...");
const framework = new Framework(config);
framework.start();

// Session management - map room+person to session ID
const sessionMap = new Map();

function getSessionId(roomId, personId) {
  const key = roomId + "-" + personId;
  if (!sessionMap.has(key)) {
    sessionMap.set(key, "webex-" + Date.now() + "-" + Math.random().toString(36).substring(2, 11));
  }
  return sessionMap.get(key);
}

// Query CX Agent API - handles SSE streaming response
async function queryAgent(message, sessionId) {
  console.log("queryAgent called: message=\"" + message + "\", sessionId=\"" + sessionId + "\"");
  
  var payload = {
    message: message,
    session_id: sessionId,
  };

  try {
    console.log("Fetching " + CX_AGENT_API + "...");
    var response = await fetch(CX_AGENT_API, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(payload),
    });

    console.log("API response status: " + response.status);
    
    if (!response.ok) {
      var errorText = await response.text();
      console.error("API error: " + response.status + " - " + errorText);
      throw new Error("API returned " + response.status + ": " + errorText);
    }

    // Read the full response as text
    var rawText = await response.text();
    console.log("Raw response length: " + rawText.length + " bytes");
    
    // Check if it is SSE format (starts with "data:")
    if (rawText.startsWith("data:")) {
      // Parse SSE: each line is "data: {json}" or empty
      var fullContent = "";
      var sources = [];
      var lines = rawText.split("\n");
      
      for (var i = 0; i < lines.length; i++) {
        var line = lines[i].trim();
        if (line.startsWith("data:")) {
          var jsonStr = line.substring(5).trim();
          if (jsonStr) {
            try {
              var chunk = JSON.parse(jsonStr);
              if (chunk.content) {
                fullContent += chunk.content;
              }
              if (chunk.sources) {
                sources = chunk.sources;
              }
            } catch (parseErr) {
              // Skip malformed chunks
              console.log("Skipping malformed SSE chunk: " + jsonStr.substring(0, 50));
            }
          }
        }
      }
      
      console.log("Parsed SSE content length: " + fullContent.length + " chars");
      
      // Append sources if present
      if (sources && sources.length > 0) {
        fullContent += "\n\n**Sources:**\n";
        for (var j = 0; j < sources.length; j++) {
          fullContent += (j + 1) + ". " + sources[j] + "\n";
        }
      }
      
      return fullContent || "No response content received";
    } else {
      // Try parsing as plain JSON
      var data = JSON.parse(rawText);
      return data.answer || data.response || data.message || "No response received";
    }
  } catch (error) {
    console.error("Error querying CX Agent:", error.message);
    throw error;
  }
}

// Framework event handlers
framework.on("initialized", function() {
  console.log("Bot framework initialized! [Press CTRL-C to quit]");
});

framework.on("spawn", function(bot) {
  console.log("Found bot in existing space: " + bot.room.title);
});

// Help command
framework.hears(
  /^(help|\/help|\?)$/i,
  function(bot, trigger) {
    var helpMsg =
      "**CX Knowledge Base Bot**\n\n" +
      "I can help answer questions about CX knowledge and look up Cisco employee information.\n\n" +
      "**Commands:**\n" +
      "- `help` - Show this message\n" +
      "- `clear` - Clear conversation history\n\n" +
      "Just type your question and I will do my best to help!";
    bot.say("markdown", helpMsg);
  },
  "**help**: Show available commands",
  0
);

// Clear conversation history
framework.hears(
  /^(clear|\/clear|reset|\/reset|new|\/new)$/i,
  function(bot, trigger) {
    var key = bot.room.id + "-" + trigger.person.id;
    sessionMap.delete(key);
    bot.say("markdown", "Conversation history cleared. Start fresh!");
  },
  "**clear**: Clear conversation history",
  0
);

// Main handler - forward all other messages to CX Agent
framework.hears(
  /.*/,
  function(bot, trigger) {
    var userMessage = trigger.text.trim();
    
    // Get bot display name to strip it
    var botName = bot.person.displayName;
    console.log("Raw message: \"" + userMessage + "\", Bot name: \"" + botName + "\"");
    
    // Strip bot name from start of message (case-insensitive)
    if (botName) {
      var lowerMsg = userMessage.toLowerCase();
      var lowerBot = botName.toLowerCase();
      
      if (lowerMsg.startsWith(lowerBot)) {
        userMessage = userMessage.substring(botName.length).trim();
        console.log("After stripping bot name: \"" + userMessage + "\"");
      }
    }
    
    // Skip empty messages
    if (!userMessage) {
      console.log("Skipping empty message after cleanup");
      return;
    }

    console.log("Final clean query from " + trigger.person.displayName + ": \"" + userMessage + "\"");
    
    // Get or create session ID for this user/space combo
    var sessionId = getSessionId(bot.room.id, trigger.person.id);
    console.log("Using session ID: " + sessionId);
    
    // Query the CX Agent
    queryAgent(userMessage, sessionId)
      .then(function(response) {
        console.log("Got response (" + response.length + " chars)");
        return bot.say("markdown", response);
      })
      .then(function() {
        console.log("Response sent successfully to Webex");
      })
      .catch(function(error) {
        console.error("Error in message handler:", error.message);
        bot.say("markdown", "Sorry, I encountered an error processing your request. Please try again.");
      });
  },
  99999
);

// Health check endpoint
app.get("/", function(req, res) {
  res.send("CX Knowledge Base Bot is running!");
});

app.get("/health", function(req, res) {
  res.json({ status: "ok", uptime: process.uptime() });
});

// Webhook endpoint for Webex
app.post("/", webhook(framework));
app.post("/webhook", webhook(framework));

// Start server
var PORT = process.env.PORT || 7001;
var server = app.listen(PORT, function() {
  console.log("Bot server listening on port " + PORT);
});

// Graceful shutdown
process.on("SIGTERM", function() {
  console.log("Received SIGTERM, shutting down...");
  server.close();
  framework.stop().then(function() {
    process.exit();
  });
});
