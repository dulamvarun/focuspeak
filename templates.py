"""Focuspeak HTML Page Templates generated purely in Python."""

import html

PYSCRIPT_VERSION = "2026.7.3"


def _safe_theme(theme: str) -> str:
    return "light" if theme == "light" else "dark"


def _render_head(title: str, theme: str) -> str:
    safe_title = html.escape(title, quote=True)
    safe_theme = _safe_theme(theme)
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="{safe_theme}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
  <meta name="theme-color" content="#ff9f0a">
  <title>{safe_title}</title>
  <link rel="manifest" href="/manifest.json">
  <link rel="icon" href="/media/icon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/media/icon-192.png">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">
  <link rel="stylesheet" href="https://pyscript.net/releases/{PYSCRIPT_VERSION}/core.css">
  <link rel="stylesheet" href="/style.css">
  <script type="module" src="https://pyscript.net/releases/{PYSCRIPT_VERSION}/core.js"></script>
</head>"""


def _render_login_dialog() -> str:
    return """  <dialog id="loginDialog" class="glass-card login-dialog">
    <form id="loginForm">
      <div class="dialog-header">
        <h3 id="authTitle">Login to Focuspeak</h3>
        <button class="btn btn-secondary btn-sm dialog-close-x" type="button" id="closeLogin" aria-label="Cancel">Cancel</button>
      </div>
      <div class="ios-grouped-fields">
        <label class="settings-label" id="signupNameLabel" hidden><span>Name</span><input class="settings-input" name="name" autocomplete="name" maxlength="80" placeholder="Your name"></label>
        <label class="settings-label"><span>Email</span><input class="settings-input" name="email" type="email" autocomplete="username" placeholder="name@example.com" required></label>
        <label class="settings-label"><span>Password</span><input class="settings-input" name="password" type="password" autocomplete="current-password" placeholder="Required" required></label>
      </div>
      <p id="loginError" role="alert"></p>
      <p id="authMessage" role="status"></p>
      <div class="settings-actions">
        <button class="btn btn-secondary" type="button" id="logoutButton" hidden>Sign Out</button>
        <button class="btn btn-primary btn-block" id="authSubmit" type="submit">Continue</button>
      </div>
    </form>
  </dialog>"""


def _render_ai_coach_card() -> str:
    return """          <aside class="ai-card glass-card" id="ai-coach" aria-label="FocusBot">
            <div class="ai-coach-header">
              <div class="ai-avatar">
                <i class="fa-solid fa-sparkles" aria-hidden="true"></i>
              </div>
              <div class="ai-header-meta">
                <h3 class="ai-name">FocusBot</h3>
                <p class="ai-status"><span class="status-dot"></span> AI Assistant</p>
              </div>
            </div>

            <div class="ai-bubble" id="aiAdvice">
              <div class="ai-msg ai-msg-bot">
                <div class="ai-msg-bot-label">FocusBot</div>
                <div>Ready when you are. Ask about concepts, essay structure, practice problems, or a quick study plan.</div>
              </div>
            </div>

            <div class="ai-actions">
              <button id="getTipBtn" class="btn btn-tonal btn-sm" type="button">
                <i class="fa-solid fa-lightbulb" aria-hidden="true"></i> Tip
              </button>
              <button id="getPlanBtn" class="btn btn-tonal btn-sm" type="button">
                <i class="fa-solid fa-calendar-check" aria-hidden="true"></i> 2h Plan
              </button>
              <button id="getMotivationBtn" class="btn btn-tonal btn-sm" type="button">
                <i class="fa-solid fa-bolt" aria-hidden="true"></i> Boost
              </button>
              <button id="clearChatBtn" class="btn btn-tonal btn-sm" type="button" title="Reset chat history">
                <i class="fa-solid fa-rotate-right" aria-hidden="true"></i> Reset
              </button>
            </div>

            <form id="aiChatForm" class="ai-chat-form">
              <div class="ai-input-wrapper">
                <input
                  type="text"
                  id="aiUserInput"
                  class="ai-chat-input"
                  placeholder="Message FocusBot..."
                  autocomplete="off"
                  maxlength="300"
                />
                <button type="submit" id="aiSendBtn" class="ai-send-btn" aria-label="Send message">
                  <i class="fa-solid fa-arrow-up" aria-hidden="true"></i>
                </button>
              </div>
            </form>
          </aside>"""


def _render_focus_gradient_svg() -> str:
    return """  <svg width="0" height="0" style="position:absolute" aria-hidden="true">
    <defs>
      <linearGradient id="focusGradient" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#FF9F0A"/>
        <stop offset="100%" stop-color="#FF6961"/>
      </linearGradient>
    </defs>
  </svg>"""


def _render_timer_card() -> str:
    return """          <div class="timer-card glass-card">
            <div class="timer-card-top">
              <div class="timer-modes">
                <button class="mode-tab active" data-time="1500" data-label="Focus Session">Focus (25m)</button>
                <button class="mode-tab" data-time="300" data-label="Short Break">Short Break (5m)</button>
                <button class="mode-tab" data-time="900" data-label="Long Break">Long Break (15m)</button>
              </div>
              <button id="timerSettingsBtn" class="icon-button timer-settings-btn" title="Timer Settings" aria-label="Timer Settings">
                <i class="fa-solid fa-sliders" aria-hidden="true"></i>
              </button>
            </div>

            <div class="timer-circle-wrap">
              <svg class="progress-ring" width="220" height="220" viewBox="0 0 220 220">
                <circle class="progress-ring-bg" stroke="currentColor" stroke-width="8" fill="transparent" r="95" cx="110" cy="110"/>
                <circle class="progress-ring-fg" id="progressRing" stroke="currentColor" stroke-width="8" fill="transparent" r="95" cx="110" cy="110"/>
              </svg>
              <div class="timer-center-info">
                <span id="timeDisplay" class="time-text">25:00</span>
                <span id="sessionStatus" class="session-label">Ready to Focus</span>
              </div>
            </div>

            <div class="timer-controls">
              <button id="startTimerBtn" class="btn btn-primary btn-lg" title="Start / Pause (Space)">
                <i class="fa-solid fa-play" id="playIcon"></i> <span id="startBtnText">Start</span>
              </button>
              <button id="resetTimerBtn" class="btn btn-secondary btn-lg" title="Reset Timer (R)">
                <i class="fa-solid fa-rotate-left" aria-hidden="true"></i> Reset
              </button>
            </div>

            <div class="quick-stats">
              <div class="stat-box">
                <span class="stat-num" id="sessionsCompleted">0</span>
                <span class="stat-text">Sessions</span>
              </div>
              <div class="stat-box">
                <span class="stat-num" id="minutesFocused">0m</span>
                <span class="stat-text">Focus Time</span>
              </div>
            </div>
          </div>"""


def _render_timer_settings_modal() -> str:
    return """  <div id="timerSettingsModal" class="settings-modal-backdrop" aria-hidden="true">
    <div class="settings-modal glass-card" role="dialog" aria-label="Timer Settings">
      <div class="dialog-header">
        <h3 class="settings-title">Timer Durations</h3>
        <button id="settingsCancelBtn" class="btn btn-secondary btn-sm" type="button">Cancel</button>
      </div>
      <div class="settings-fields ios-grouped-fields">
        <label class="settings-label"><span>Focus (min)</span>
          <input type="number" id="settingFocus" class="settings-input" min="1" max="120" value="25">
        </label>
        <label class="settings-label"><span>Short Break (min)</span>
          <input type="number" id="settingShort" class="settings-input" min="1" max="60" value="5">
        </label>
        <label class="settings-label"><span>Long Break (min)</span>
          <input type="number" id="settingLong" class="settings-input" min="1" max="120" value="15">
        </label>
      </div>
      <p id="settingsError" class="settings-error" style="display:none"></p>
      <div class="settings-actions">
        <button id="settingsSaveBtn" class="btn btn-primary btn-block" type="button">Save Changes</button>
      </div>
    </div>
  </div>"""


def _render_nav(brand_href: str, timer_href: str) -> str:
    return f"""  <header class="navbar analytics-navigation">
    <div class="nav-container">
      <a href="{brand_href}" class="brand">
        <span class="brand-icon"><i class="fa-solid fa-bolt" aria-hidden="true"></i></span>
        <span class="brand-name">Focuspeak</span>
      </a>
      <nav class="nav-links" aria-label="Primary">
        <a href="{timer_href}">Timer</a>
        <a href="/analytics.html">Analytics</a>
        <a href="/ai-coach.html">FocusBot</a>
        <a href="#create-account" id="createAccountButton">Sign Up</a>
      </nav>
      <div class="nav-actions">
        <button id="themeToggle" class="icon-button" title="Toggle Theme" aria-label="Toggle theme">
          <i class="fa-solid fa-moon" id="themeIcon"></i>
        </button>
        <a href="#login" id="loginButton"><i class="fa-solid fa-circle-user" aria-hidden="true"></i> <span id="loginLabel">Login</span></a>
      </div>
    </div>
  </header>"""


def _render_pyscript_tag() -> str:
    return """  <script>
    window.addEventListener("beforeinstallprompt", function (e) {
      e.preventDefault();
      window.__focuspeakInstallPrompt = e;
    });
    window.addEventListener("keydown", function (e) {
      if (window.__focuspeakReady || e.ctrlKey || e.metaKey || e.altKey || e.repeat) return;
      if (e.code !== "Space" && e.key !== " ") return;
      if (!document.querySelector(".timer-card")) return;
      var el = document.activeElement;
      if (el && (/^(INPUT|TEXTAREA|SELECT)$/.test(el.tagName) || el.isContentEditable)) return;
      var settings = document.getElementById("timerSettingsModal");
      var login = document.getElementById("loginDialog");
      if ((settings && settings.classList.contains("open")) || (login && login.open)) return;
      e.preventDefault();
      window.__focuspeakPendingSpace = true;
    });
  </script>
  <script type="py" src="/client.py"></script>"""


def render_index_page(theme: str = "dark") -> str:
    head = _render_head("Focuspeak — Study Workspace", theme)
    navbar = _render_nav("#", "/timer")
    focus_svg = _render_focus_gradient_svg()
    timer_card = _render_timer_card()
    ai_card = _render_ai_coach_card()
    timer_settings = _render_timer_settings_modal()
    login_dialog = _render_login_dialog()
    py_tag = _render_pyscript_tag()
    return f"""{head}
<body>
{focus_svg}

  <section id="videoBackground" class="study-split hidden" role="dialog" aria-label="Study With Me">
    <div class="study-video-panel glass-card">
      <div class="study-heading">
        <h2 id="studyVideoTitle">Study With Me</h2>
        <div class="study-heading-actions">
          <button id="studyVideoPlay" class="btn btn-secondary btn-sm">Play / Pause</button>
          <button id="closeVideoBgBtn" class="btn btn-secondary btn-sm" aria-label="Close study video">Done</button>
        </div>
      </div>
      <div class="study-screen">
        <iframe referrerpolicy="strict-origin-when-cross-origin" id="bgVideoIframe" title="Study With Me video" allow="autoplay; encrypted-media; fullscreen" allowfullscreen hidden></iframe>
        <video id="studyNativeVideo" controls playsinline hidden></video>
      </div>
      <p id="studyVideoError" role="status"></p>
      <a id="studyVideoFallback" target="_blank" rel="noopener" hidden>Open saved video on YouTube</a>
    </div>
    <div id="studyTimerSlot" class="study-timer-slot"></div>
  </section>

{navbar}

  <main>
    <section class="workspace-header-section">
      <div class="container timer-station-container">
        <div class="workspace-topbar">
          <div class="workspace-title-group">
            <h1 class="workspace-title">Study Session</h1>
            <p class="workspace-subtitle">Tasks, Pomodoro intervals, and FocusBot in one quiet workspace.</p>
          </div>
          <div class="workspace-actions">
            <button id="focusModeToggle" class="btn btn-primary" title="Enter Focus Mode (F)">Enter Focus Mode</button>
            <a href="/ai-coach.html" class="btn btn-secondary">
              <i class="fa-solid fa-message" aria-hidden="true"></i> Full FocusBot
            </a>
            <button id="installAppBtn" class="btn btn-secondary" type="button" title="Install Focuspeak App">
              <i class="fa-solid fa-download" aria-hidden="true"></i> Install
            </button>
            <a href="/admin" hidden data-admin-link class="btn btn-secondary">
              <i class="fa-solid fa-sliders" aria-hidden="true"></i> Admin
            </a>
          </div>
        </div>
      </div>
    </section>

    <section id="timer-demo" class="timer-section">
      <div class="container timer-station-container">
        <div class="timer-layout-wrapper">
          <aside class="tasks-sidebar glass-card" id="tasksSidebar" aria-label="Focus Tasks Sidebar">
            <div class="tasks-header">
              <div class="tasks-title-wrap">
                <span class="tasks-icon"><i class="fa-solid fa-check" aria-hidden="true"></i></span>
                <h3 class="tasks-title">Reminders</h3>
              </div>
              <span class="tasks-counter" id="tasksCounter" title="Completed / Total tasks">0/0</span>
            </div>

            <form id="taskForm" class="task-input-form">
              <input type="text" id="taskInput" class="task-input" placeholder="New focus task..." maxlength="90" autocomplete="off" required />
              <button type="submit" id="addTaskBtn" class="btn btn-primary task-add-btn" title="Add task" aria-label="Add task">
                <i class="fa-solid fa-plus" aria-hidden="true"></i>
              </button>
            </form>

            <div class="tasks-filter-bar" role="tablist" aria-label="Filter tasks">
              <button type="button" class="task-filter-btn active" data-filter="all">All</button>
              <button type="button" class="task-filter-btn" data-filter="active">Active</button>
              <button type="button" class="task-filter-btn" data-filter="completed">Done</button>
            </div>

            <ul class="tasks-list" id="tasksList" aria-live="polite">
              <li class="task-skeleton" aria-hidden="true"></li>
              <li class="task-skeleton" aria-hidden="true"></li>
              <li class="task-skeleton" aria-hidden="true"></li>
            </ul>

            <div class="tasks-footer">
              <span class="tasks-hint">Tap a task to complete</span>
              <button type="button" id="clearCompletedBtn" class="btn-clear-done" title="Clear completed tasks">Clear Done</button>
            </div>
          </aside>

{timer_card}

{ai_card}
        </div>
        <p class="shortcuts-strip" aria-label="Keyboard shortcuts">
          <span>Shortcuts:</span>
          <span><kbd>Space</kbd> Start / Pause</span>
          <span><kbd>R</kbd> Reset</span>
          <span><kbd>F</kbd> Focus Mode</span>
          <span><kbd>M</kbd> Mute</span>
        </p>
      </div>
    </section>
  </main>

  <div id="focusOverlay" class="focus-overlay" aria-modal="true" role="dialog">
    <div class="focus-inner">
      <div class="focus-top-bar">
        <div class="focus-panel-toggles">
          <button id="focusTasksToggle" class="btn btn-secondary btn-sm focus-panel-btn"><i class="fa-solid fa-list-check" aria-hidden="true"></i> Reminders</button>
          <button id="focusAIToggle" class="btn btn-secondary btn-sm focus-panel-btn"><i class="fa-solid fa-sparkles" aria-hidden="true"></i> FocusBot</button>
        </div>
        <button id="exitFocusMode" class="btn btn-danger btn-sm"><i class="fa-solid fa-xmark" aria-hidden="true"></i> End Focus</button>
      </div>
      <div class="focus-content" id="focusContent">
      </div>
    </div>
  </div>

  <div class="floating-capsule-player is-loading" id="miniPlayer">
    <div class="capsule-track">
      <div class="capsule-body">
        <div class="capsule-picker">
          <div class="capsule-track-info" id="capsuleTrackInfo" title="Switch track or study video">
            <span id="miniTrackTitle" class="capsule-title">Loading track...</span>
            <span id="miniTrackCategory" class="capsule-sub">ADHD Focus</span>
          </div>
          <i class="fa-solid fa-chevron-down capsule-picker-chevron" aria-hidden="true"></i>
          <select id="trackSelect" class="capsule-select-overlay" title="Select ADHD Track or Study Video" aria-label="Select audio track or study video"></select>
        </div>
        <div class="capsule-controls">
          <button id="muteBtn" class="capsule-play-btn" type="button" title="Mute / Unmute (M)" aria-label="Mute or unmute audio">
            <i class="fa-solid fa-volume-high" id="muteIcon"></i>
          </button>
          <button id="miniPlayBtn" class="capsule-play-btn" title="Play / Pause" aria-label="Play or pause audio">
            <i class="fa-solid fa-play" id="miniPlayIcon"></i>
          </button>
        </div>
      </div>
    </div>
    <button type="button" id="musicToggle" class="capsule-cd-icon" aria-label="Minimize music player" aria-expanded="true" aria-controls="trackSelect">
      <i class="fa-solid fa-compact-disc" id="cdIcon"></i>
    </button>
  </div>

  <footer class="footer">
    <div class="container footer-content">
      <p class="copyright">© 2026 Focuspeak · <a href="/analytics.html" class="footer-link">Analytics</a><span data-admin-link hidden> · <a href="/admin" class="footer-admin-link">Admin</a></span></p>
    </div>
  </footer>

{timer_settings}
{login_dialog}
{py_tag}
</body>
</html>
"""


def render_admin_page(theme: str = "dark") -> str:
    head = _render_head("Focuspeak — Media Library Admin", theme)
    py_tag = _render_pyscript_tag()
    return f"""{head}
<body class="admin-body">
  <header class="navbar">
    <div class="nav-container">
      <a href="/index.html" class="brand">
        <span class="brand-icon"><i class="fa-solid fa-bolt" aria-hidden="true"></i></span>
        <span class="brand-name">Focuspeak <span class="badge-admin">Admin</span></span>
      </a>
      <nav class="nav-links" aria-label="Admin sections">
        <a href="/index.html">Workspace</a>
        <a href="#add-section">Add Media</a>
        <a href="#manage-section">Library</a>
      </nav>
      <div class="nav-actions">
        <a href="/index.html" class="btn btn-secondary btn-sm"><i class="fa-solid fa-chevron-left" aria-hidden="true"></i> Back</a>
      </div>
    </div>
  </header>

  <main class="container admin-container">
    <div class="supabase-banner glass-card">
      <div class="banner-left">
        <div class="supabase-logo"><i class="fa-solid fa-database" aria-hidden="true"></i></div>
        <div>
          <h3>Supabase Media Library</h3>
          <p>Project <code>iebrbiqssxhqeowjqnkp</code></p>
        </div>
      </div>
      <div class="banner-right">
        <span class="status-badge" id="dbStatusBadge"><i class="fa-solid fa-circle-check" aria-hidden="true"></i> Connected</span>
      </div>
    </div>

    <div class="admin-stats-grid">
      <div class="stat-card glass-card">
        <span class="stat-icon icon-purple"><i class="fa-solid fa-music" aria-hidden="true"></i></span>
        <div>
          <h4 id="statAudioCount">0</h4>
          <p>Audio Tracks</p>
        </div>
      </div>
      <div class="stat-card glass-card">
        <span class="stat-icon icon-blue"><i class="fa-solid fa-video" aria-hidden="true"></i></span>
        <div>
          <h4 id="statVideoCount">0</h4>
          <p>Study Videos</p>
        </div>
      </div>
      <div class="stat-card glass-card">
        <span class="stat-icon icon-green"><i class="fa-solid fa-layer-group" aria-hidden="true"></i></span>
        <div>
          <h4 id="statTotalCount">0</h4>
          <p>Total Items</p>
        </div>
      </div>
    </div>

    <div class="admin-content-grid">
      <section id="add-section" class="glass-card form-card">
        <div class="card-header">
          <h3>Add Media</h3>
          <p>Add background audio or Study With Me videos.</p>
        </div>

        <form id="addMediaForm">
          <div class="form-group">
            <label for="mediaTitle">Title</label>
            <input type="text" id="mediaTitle" placeholder="e.g. 40Hz Gamma Focus Beats" required>
          </div>

          <div class="form-row">
            <div class="form-group">
              <label for="mediaType">Type</label>
              <select id="mediaType" required>
                <option value="audio">Audio (MP3 / Stream)</option>
                <option value="video">Video (YouTube / MP4)</option>
              </select>
            </div>

            <div class="form-group">
              <label for="mediaCategory">Category</label>
              <select id="mediaCategory" required>
                <option value="ADHD Focus">ADHD Focus</option>
                <option value="Binaural Beats">Binaural Beats</option>
                <option value="Lo-Fi Beats">Lo-Fi Beats</option>
                <option value="Ambient Sound">Ambient Sound</option>
                <option value="Lofi Video">Lofi Video</option>
                <option value="Study Video">Study Video</option>
              </select>
            </div>
          </div>

          <div class="form-group">
            <label for="mediaUrl">Media URL</label>
            <input type="url" id="mediaUrl" placeholder="https://..." required>
          </div>

          <button type="submit" class="btn btn-primary btn-block" id="saveMediaBtn">
            <i class="fa-solid fa-cloud-arrow-up" aria-hidden="true"></i> Add to Media Library
          </button>
          <p id="formFeedback" class="form-feedback"></p>
        </form>
      </section>

      <section id="manage-section" class="glass-card table-card">
        <div class="card-header flex-between">
          <div>
            <h3>Library</h3>
            <p>Manage tracks and Study With Me videos.</p>
          </div>
          <button id="refreshLibraryBtn" class="btn btn-secondary btn-sm"><i class="fa-solid fa-rotate" aria-hidden="true"></i> Refresh</button>
        </div>

        <div class="table-responsive">
          <table class="admin-table">
            <thead>
              <tr>
                <th>ID</th>
                <th>Type</th>
                <th>Title</th>
                <th>Category</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody id="mediaTableBody">
              <tr>
                <td colspan="5" class="text-center py-4">Loading Supabase media items...</td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>
    </div>
  </main>

{py_tag}
</body>
</html>
"""


def render_timer_page(theme: str = "dark") -> str:
    head = _render_head("Timer — Focuspeak", theme)
    focus_svg = _render_focus_gradient_svg()
    timer_card = _render_timer_card()
    timer_settings = _render_timer_settings_modal()
    py_tag = _render_pyscript_tag()
    return f"""{head}
<body class="timer-page">
{focus_svg}
  <main class="timer-page-main">
    <div class="chat-page-controls">
      <a href="/" class="btn btn-secondary btn-sm"><i class="fa-solid fa-chevron-left" aria-hidden="true"></i> Focuspeak</a>
      <button id="themeToggle" class="icon-button" aria-label="Toggle theme"><i id="themeIcon" class="fa-solid fa-moon"></i></button>
    </div>
{timer_card}
    <p class="shortcuts-strip" aria-label="Keyboard shortcuts">
      <span>Shortcuts:</span>
      <span><kbd>Space</kbd> Start / Pause</span>
      <span><kbd>R</kbd> Reset</span>
    </p>
  </main>
{timer_settings}
{py_tag}
</body>
</html>
"""


def render_ai_coach_page(theme: str = "dark") -> str:
    head = _render_head("FocusBot — Focuspeak", theme)
    ai_card = _render_ai_coach_card()
    py_tag = _render_pyscript_tag()
    return f"""{head}
<body class="chat-page">
  <main class="chat-page-main">
    <div class="chat-page-controls">
      <a href="/" class="btn btn-secondary btn-sm"><i class="fa-solid fa-chevron-left" aria-hidden="true"></i> Focuspeak</a>
      <button id="themeToggle" class="icon-button" aria-label="Toggle theme"><i id="themeIcon" class="fa-solid fa-moon"></i></button>
    </div>
{ai_card}
  </main>
{py_tag}
</body>
</html>
"""


def render_analytics_page(theme: str = "dark") -> str:
    head = _render_head("Analytics — Focuspeak", theme)
    navbar = _render_nav("/", "/timer")
    login_dialog = _render_login_dialog()
    py_tag = _render_pyscript_tag()
    return f"""{head}
<body class="analytics-page">
{navbar}

  <main class="container analytics-main">
    <div class="analytics-heading">
      <div><h1>Analytics</h1><p class="section-desc">Your focus activity over time.</p></div>
      <div class="analytics-actions">
        <button id="exportAnalyticsCsv" class="btn btn-secondary btn-sm" type="button"><i class="fa-solid fa-file-csv" aria-hidden="true"></i> Export CSV</button>
        <button id="refreshAnalytics" class="btn btn-secondary btn-sm" type="button"><i class="fa-solid fa-rotate" aria-hidden="true"></i> Refresh</button>
      </div>
    </div>
    <p id="analyticsStatus" role="status">Loading your analytics…</p>
    <section id="analyticsDashboard" class="is-loading">
      <div id="analyticsGuestNotice" class="analytics-guest-callout glass-card" hidden>
        <span><i class="fa-solid fa-circle-info" aria-hidden="true"></i> Guest Analytics are saved only in this browser — log in so you don't lose your stats.</span>
        <button id="analyticsLoginBtn" class="btn btn-primary btn-sm" type="button">Log in to save stats</button>
      </div>
      <p id="analyticsCaption" class="analytics-caption">Last 30 days.</p>
      <article class="glass-card analytics-goal-card">
        <div class="goal-card-top">
          <div>
            <h2>Daily Focus Goal &amp; Streak</h2>
            <p id="goalProgressText" class="goal-progress-sub">0m / 60m today (0%)</p>
          </div>
          <div class="streak-badges">
            <span class="streak-pill"><i class="fa-solid fa-fire" aria-hidden="true"></i> Current: <strong id="analyticsStreak">0d</strong></span>
            <span class="streak-pill"><i class="fa-solid fa-trophy" aria-hidden="true"></i> Best: <strong id="analyticsBestStreak">0d</strong></span>
          </div>
        </div>
        <div class="goal-progress-track" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" id="goalProgressBar">
          <div class="goal-progress-fill" id="goalProgressFill"></div>
        </div>
        <form id="dailyGoalForm" class="goal-controls">
          <label for="dailyGoalInput">Daily target (min)</label>
          <input type="number" id="dailyGoalInput" class="settings-input goal-input" min="5" max="600" value="60" required>
          <button type="submit" class="btn btn-secondary btn-sm">Update Goal</button>
        </form>
      </article>
      <div class="analytics-summary">
        <article class="glass-card"><span>Focus Mode</span><strong id="analyticsFocusMode">0m</strong></article>
        <article class="glass-card"><span>Pomodoro Focus</span><strong id="analyticsFocus">0m</strong></article>
        <article class="glass-card"><span>Sessions</span><strong id="analyticsSessions">0</strong></article>
        <article class="glass-card"><span>Breaks</span><strong id="analyticsBreak">0m</strong></article>
      </div>
      <div class="analytics-charts">
        <article class="glass-card analytics-chart"><h2>Daily Focus &amp; Breaks</h2><p>Minutes per day · Last 7 days</p><div class="analytics-legend"><span><i class="legend-focus"></i> Focus</span><span><i class="legend-break"></i> Breaks</span></div><svg id="analyticsTimeChart" viewBox="0 0 700 250" role="img" aria-label="Daily Pomodoro focus and break minutes"></svg></article>
        <article class="glass-card analytics-chart"><h2>Completed Sessions</h2><p>Pomodoros per day · Last 7 days</p><svg id="analyticsSessionsChart" viewBox="0 0 700 250" role="img" aria-label="Completed Pomodoro sessions per day"></svg></article>
        <article class="glass-card analytics-chart"><h2>Focus Mode Activity</h2><p>Minutes per day · Last 7 days</p><svg id="analyticsModeChart" viewBox="0 0 700 250" role="img" aria-label="Daily time spent in Focus Mode"></svg></article>
        <article class="glass-card analytics-chart"><h2>Focus Balance</h2><p>Last 30 days · Pomodoro ratio</p><div id="analyticsBalance" class="analytics-balance" role="img"></div><p id="analyticsBalanceLabel"></p></article>
      </div>
      <p class="analytics-caption">Focus Mode counts time while its workspace is open. Pomodoro focus and breaks count while the timer runs.</p>
      <details class="glass-card analytics-details"><summary>Daily Totals</summary><div class="analytics-table-wrap"><table><thead><tr><th>Date</th><th>Focus Mode</th><th>Pomodoro Focus</th><th>Sessions</th><th>Breaks</th></tr></thead><tbody id="analyticsTable"></tbody></table></div></details>
    </section>
  </main>
{login_dialog}
{py_tag}
</body>
</html>
"""
