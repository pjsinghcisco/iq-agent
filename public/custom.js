// CX Knowledge Base - Custom JavaScript
// Features: Collapsible Sidebar, Chat History Persistence, Theme Support

(function() {
  var STORAGE_KEY = "cx_chat_history";
  var SIDEBAR_STATE_KEY = "cx_sidebar_state";
  var CURRENT_CHAT_KEY = "cx_current_chat";
  var CIRCUIT_LOGO_URL = "/public/circuit-logo.jpg";
  var SIDEBAR_WIDTH = 280;
  
  // ==================== Storage Functions ====================
  function getSidebarState() {
    return localStorage.getItem(SIDEBAR_STATE_KEY) !== "collapsed";
  }
  
  function setSidebarState(isOpen) {
    localStorage.setItem(SIDEBAR_STATE_KEY, isOpen ? "open" : "collapsed");
  }
  
  function getChatHistory() {
    try {
      var data = localStorage.getItem(STORAGE_KEY);
      return data ? JSON.parse(data) : [];
    } catch (e) {
      console.error("Error reading chat history:", e);
      return [];
    }
  }
  
  function saveChatHistory(history) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(history));
      console.log("Chat history saved:", history.length, "chats");
    } catch (e) {
      console.error("Error saving chat history:", e);
    }
  }
  
  function getCurrentChatId() {
    return sessionStorage.getItem(CURRENT_CHAT_KEY);
  }
  
  function setCurrentChatId(id) {
    sessionStorage.setItem(CURRENT_CHAT_KEY, id);
    console.log("Current chat ID set:", id);
  }
  
  function generateChatId() {
    return "chat_" + Date.now() + "_" + Math.random().toString(36).substr(2, 9);
  }
  
  // ==================== Chat Management ====================
  function saveCurrentChat(title) {
    var chatId = getCurrentChatId();
    if (!chatId) {
      chatId = generateChatId();
      setCurrentChatId(chatId);
    }
    
    var history = getChatHistory();
    var existingIndex = history.findIndex(function(c) { return c.id === chatId; });
    
    // Get current messages from DOM
    var messages = getMessagesFromDOM();
    
    var chatData = {
      id: chatId,
      title: title || getFirstUserMessage() || "New Chat",
      messages: messages,
      timestamp: Date.now(),
      date: new Date().toLocaleDateString()
    };
    
    if (existingIndex >= 0) {
      history[existingIndex] = chatData;
    } else {
      history.unshift(chatData);
    }
    
    // Keep max 50 chats
    if (history.length > 50) {
      history = history.slice(0, 50);
    }
    
    saveChatHistory(history);
    renderChatHistory();
    
    return chatId;
  }
  
  function getMessagesFromDOM() {
    var messages = [];
    var messageElements = document.querySelectorAll("[class*=\"step\"], [class*=\"message\"]");
    
    messageElements.forEach(function(el) {
      var isUser = el.className.indexOf("user") >= 0 || el.className.indexOf("User") >= 0;
      var content = el.textContent.trim();
      if (content) {
        messages.push({
          role: isUser ? "user" : "assistant",
          content: content.substring(0, 500) // Limit content length
        });
      }
    });
    
    return messages;
  }
  
  function getFirstUserMessage() {
    var userMessages = document.querySelectorAll("[class*=\"user\"] [class*=\"message\"], [class*=\"User\"] [class*=\"Message\"]");
    for (var i = 0; i < userMessages.length; i++) {
      var text = userMessages[i].textContent.trim();
      if (text.length > 0) {
        return text.length > 40 ? text.substring(0, 40) + "..." : text;
      }
    }
    
    // Also check input history
    var allMessages = document.querySelectorAll("[class*=\"step\"], [class*=\"message\"]");
    for (var j = 0; j < allMessages.length; j++) {
      var el = allMessages[j];
      if (el.className.indexOf("user") >= 0 || el.className.indexOf("User") >= 0) {
        var text = el.textContent.trim();
        if (text.length > 0) {
          return text.length > 40 ? text.substring(0, 40) + "..." : text;
        }
      }
    }
    
    return null;
  }
  
  function deleteChat(chatId) {
    var history = getChatHistory();
    history = history.filter(function(c) { return c.id !== chatId; });
    saveChatHistory(history);
    
    if (getCurrentChatId() === chatId) {
      startNewChat();
    } else {
      renderChatHistory();
    }
  }
  
  function loadChat(chatId) {
    // Save current chat first
    var currentId = getCurrentChatId();
    if (currentId && currentId !== chatId) {
      saveCurrentChat();
    }
    
    setCurrentChatId(chatId);
    renderChatHistory();
    
    // In a real app, you would load the chat messages here
    // For now, just highlight the selected chat
    console.log("Loading chat:", chatId);
  }
  
  function startNewChat() {
    // Save current chat before starting new one
    var currentId = getCurrentChatId();
    if (currentId) {
      var firstMessage = getFirstUserMessage();
      if (firstMessage) {
        saveCurrentChat(firstMessage);
      }
    }
    
    // Start fresh
    var newId = generateChatId();
    setCurrentChatId(newId);
    renderChatHistory();
    
    // Reload to clear messages
    window.location.reload();
  }
  
  // ==================== Toggle Sidebar ====================
  function toggleSidebar() {
    var sidebar = document.getElementById("chat-history-sidebar");
    var toggle = document.getElementById("sidebar-toggle");
    if (!sidebar || !toggle) return;
    
    var isOpen = !sidebar.classList.contains("collapsed");
    
    if (isOpen) {
      sidebar.classList.add("collapsed");
      document.body.classList.add("sidebar-collapsed");
      toggle.innerHTML = "☰";
      toggle.title = "Open Sidebar";
      toggle.style.left = "8px";
      setSidebarState(false);
    } else {
      sidebar.classList.remove("collapsed");
      document.body.classList.remove("sidebar-collapsed");
      toggle.innerHTML = "✕";
      toggle.title = "Close Sidebar";
      toggle.style.left = (SIDEBAR_WIDTH + 8) + "px";
      setSidebarState(true);
    }
  }
  
  // ==================== UI Creation ====================
  function createSidebar() {
    if (document.getElementById("chat-history-sidebar")) return;
    
    var isOpen = getSidebarState();
    
    // Create sidebar
    var sidebar = document.createElement("div");
    sidebar.id = "chat-history-sidebar";
    sidebar.className = "chat-history-sidebar" + (isOpen ? "" : " collapsed");
    
    sidebar.innerHTML = 
      "<button class=\"new-chat-btn\" onclick=\"window.cxStartNewChat()\">" +
        "<span style=\"font-size: 18px; margin-right: 8px;\">+</span> New Chat" +
      "</button>" +
      "<h3>Chat History</h3>" +
      "<div id=\"chat-history-list\"></div>";
    
    document.body.prepend(sidebar);
    
    // Create toggle button
    var toggle = document.createElement("button");
    toggle.id = "sidebar-toggle";
    toggle.innerHTML = isOpen ? "✕" : "☰";
    toggle.title = isOpen ? "Close Sidebar" : "Open Sidebar";
    toggle.onclick = toggleSidebar;
    toggle.style.cssText = 
      "position: fixed !important;" +
      "left: " + (isOpen ? (SIDEBAR_WIDTH + 8) : 8) + "px;" +
      "top: 16px;" +
      "z-index: 1100;" +
      "background-color: #041020;" +
      "border: 1px solid rgba(2, 200, 255, 0.3);" +
      "border-radius: 8px;" +
      "padding: 10px 14px;" +
      "cursor: pointer;" +
      "color: #02C8FF;" +
      "font-size: 18px;" +
      "transition: left 0.3s ease;";
    
    document.body.appendChild(toggle);
    
    // Add body class
    document.body.classList.add("has-sidebar");
    if (!isOpen) {
      document.body.classList.add("sidebar-collapsed");
    }
    
    // Global functions
    window.cxStartNewChat = startNewChat;
    window.cxDeleteChat = deleteChat;
    window.cxLoadChat = loadChat;
    window.cxToggleSidebar = toggleSidebar;
    window.cxSaveChat = saveCurrentChat;
    
    // Initialize current chat if not set
    if (!getCurrentChatId()) {
      setCurrentChatId(generateChatId());
    }
    
    renderChatHistory();
  }
  
  function renderChatHistory() {
    var list = document.getElementById("chat-history-list");
    if (!list) return;
    
    var history = getChatHistory();
    var currentId = getCurrentChatId();
    
    if (history.length === 0) {
      list.innerHTML = "<p style=\"color: #718096; font-size: 13px; text-align: center; padding: 20px;\">No chat history yet</p>";
      return;
    }
    
    var html = "";
    history.forEach(function(chat) {
      var activeClass = chat.id === currentId ? " active" : "";
      html += "<div class=\"chat-history-item" + activeClass + "\" onclick=\"window.cxLoadChat( + chat.id + )\">";
      html += "<button class=\"delete-btn\" onclick=\"event.stopPropagation(); window.cxDeleteChat( + chat.id + )\" title=\"Delete\">×</button>";
      html += "<div class=\"title\">" + escapeHtml(chat.title) + "</div>";
      html += "<div class=\"date\">" + chat.date + "</div>";
      html += "</div>";
    });
    
    list.innerHTML = html;
  }
  
  function escapeHtml(text) {
    var div = document.createElement("div");
    div.textContent = text || "";
    return div.innerHTML;
  }
  
  // ==================== Auto-save on messages ====================
  function setupAutoSave() {
    // Watch for new messages
    var observer = new MutationObserver(function(mutations) {
      var hasNewMessage = mutations.some(function(m) {
        return m.addedNodes.length > 0 && 
               Array.from(m.addedNodes).some(function(n) {
                 return n.nodeType === 1 && 
                        (n.className && (n.className.indexOf("message") >= 0 || n.className.indexOf("step") >= 0));
               });
      });
      
      if (hasNewMessage) {
        // Debounce save
        clearTimeout(window.cxSaveTimeout);
        window.cxSaveTimeout = setTimeout(function() {
          var title = getFirstUserMessage();
          if (title) {
            saveCurrentChat(title);
          }
        }, 1000);
      }
    });
    
    // Observe the messages container
    var messagesContainer = document.querySelector("[class*=\"messagesContainer\"], [class*=\"messageList\"], main");
    if (messagesContainer) {
      observer.observe(messagesContainer, { childList: true, subtree: true });
    }
    
    // Also observe body for initial load
    observer.observe(document.body, { childList: true, subtree: true });
  }
  
  // ==================== Hide Edit Button ====================
  function hideEditButton() {
    // Find and hide edit/pencil buttons
    var buttons = document.querySelectorAll("button");
    buttons.forEach(function(btn) {
      var svg = btn.querySelector("svg");
      if (svg) {
        var path = svg.querySelector("path");
        if (path) {
          var d = path.getAttribute("d");
          // Pencil icon path typically contains these patterns
          if (d && (d.indexOf("M3 17.25") >= 0 || d.indexOf("pencil") >= 0 || d.indexOf("edit") >= 0)) {
            btn.style.display = "none";
          }
        }
      }
      
      // Also check aria-label
      var label = btn.getAttribute("aria-label") || "";
      if (label.toLowerCase().indexOf("edit") >= 0 || label.toLowerCase().indexOf("pencil") >= 0) {
        btn.style.display = "none";
      }
    });
    
    // Hide by class
    var editBtns = document.querySelectorAll("[class*=\"edit\"], [class*=\"Edit\"]");
    editBtns.forEach(function(el) {
      if (el.tagName === "BUTTON" || el.tagName === "A") {
        el.style.display = "none";
      }
    });
  }
  
  // ==================== Initialize ====================
  function initialize() {
    createSidebar();
    hideEditButton();
    setupAutoSave();
    
    // Periodically hide edit button (in case it gets re-added)
    setInterval(hideEditButton, 2000);
  }
  
  // Run initialization
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initialize);
  } else {
    initialize();
  }
  
  setTimeout(initialize, 500);
  setTimeout(initialize, 1500);
  
  console.log("CX Knowledge Base JS loaded");
})();
