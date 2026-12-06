"""FocusPulse HTML Page Templates generated purely in Python."""

import html

PYSCRIPT_VERSION = "2026.7.3"


def _safe_theme(theme: str) -> str:
    return "light" if theme == "light" else "dark"


def _safe_palette(palette: str) -> str:
    return "rowdy" if palette == "rowdy" else "original"


def _render_head(title: str, theme: str, palette: str) -> str:
    safe_title = html.escape(title, quote=True)
    safe_theme = _safe_theme(theme)
    safe_palette = _safe_palette(palette)
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="{safe_theme}" data-palette="{safe_palette}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
  <title>{safe_title}</title>
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">
  <link rel="stylesheet" href="https://pyscript.net/releases/{PYSCRIPT_VERSION}/core.css">
  <link rel="stylesheet" href="/style.css">
  <script type="module" src="https://pyscript.net/releases/{PYSCRIPT_VERSION}/core.js"></script>
</head>"""


def _render_login_dialog() -> str:
    return """  <dialog id="loginDialog" class="glass-card login-dialog">
    <form id="loginForm">
      <div class="dialog-header">
        <h3 id="authTitle">Login to FocusPulse</h3>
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
    return """          <aside class="ai-card glass-card" id="ai-coach" aria-label="AI Study Coach">
            <div class="ai-coach-header">
              <div class="ai-avatar">
                <i class="fa-solid fa-sparkles" aria-hidden="true"></i>
              </div>
              <div class="ai-header-meta">
                <h3 class="ai-name">FocusBot</h3>
                <p class="ai-status"><span class="status-dot"></span> Study Coach</p>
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


def _render_nav(brand_href: str, timer_href: str) -> str:
    return f"""  <header class="navbar analytics-navigation">
    <div class="nav-container">
      <a href="{brand_href}" class="brand">
        <span class="brand-icon"><i class="fa-solid fa-bolt" aria-hidden="true"></i></span>
        <span class="brand-name">FocusPulse</span>
      </a>
      <nav class="nav-links" aria-label="Primary">
        <a href="{timer_href}">Timer</a>
        <a href="/analytics.html" target="_blank" rel="noopener">Analytics</a>
        <a href="/ai-coach.html" target="_blank" rel="noopener">Coach</a>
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
    return '  <script type="py" src="/client.py"></script>'


def render_index_page(theme: str = "dark", palette: str = "original") -> str:
    head = _render_head("FocusPulse — Study Workspace", theme, palette)
    navbar = _render_nav("#", "#timer-demo")
    ai_card = _render_ai_coach_card()
    login_dialog = _render_login_dialog()
    py_tag = _render_pyscript_tag()
    return f"""{head}
<body>
  <svg width="0" height="0" style="position:absolute" aria-hidden="true">
    <defs>
      <linearGradient id="focusGradient" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#0A84FF"/>
        <stop offset="100%" stop-color="#5E5CE6"/>
      </linearGradient>
    </defs>
  </svg>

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
            <button id="focusModeToggle" class="btn btn-primary">Enter Focus Mode</button>
            <a href="/ai-coach.html" class="btn btn-secondary" target="_blank" rel="noopener">
              <i class="fa-solid fa-message" aria-hidden="true"></i> Full Coach
            </a>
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
            </ul>

            <div class="tasks-footer">
              <span class="tasks-hint">Tap a task to complete</span>
              <button type="button" id="clearCompletedBtn" class="btn-clear-done" title="Clear completed tasks">Clear Done</button>
            </div>
          </aside>

          <div class="timer-card glass-card">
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
              <button id="startTimerBtn" class="btn btn-primary btn-lg">
                <i class="fa-solid fa-play" id="playIcon"></i> <span id="startBtnText">Start</span>
              </button>
              <button id="resetTimerBtn" class="btn btn-secondary btn-lg" title="Reset Timer">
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
          </div>

{ai_card}
        </div>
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

  <div class="floating-capsule-player" id="miniPlayer">
    <div class="capsule-left">
      <button type="button" id="musicToggle" class="capsule-cd-icon" aria-label="Minimize music player" aria-expanded="true" aria-controls="trackSelect">
        <i class="fa-solid fa-compact-disc" id="cdIcon"></i>
      </button>
      <div class="capsule-track-info" id="capsuleTrackInfo" title="Click to change track">
        <span id="miniTrackTitle" class="capsule-title">Loading track...</span>
        <span id="miniTrackCategory" class="capsule-sub">ADHD Focus</span>
      </div>
    </div>
    <select id="trackSelect" class="capsule-select-overlay" title="Select ADHD Track"></select>
    <div class="capsule-controls">
      <button id="miniPlayBtn" class="capsule-play-btn" title="Play / Pause" aria-label="Play or pause audio">
        <i class="fa-solid fa-play" id="miniPlayIcon"></i>
      </button>
    </div>
  </div>

  <footer class="footer">
    <div class="container footer-content">
      <p class="copyright">© 2026 FocusPulse · <a href="/analytics.html" target="_blank" rel="noopener" class="footer-link">Analytics</a><span data-admin-link hidden> · <a href="/admin" class="footer-admin-link">Admin</a></span></p>
    </div>
  </footer>

  <div id="timerSettingsModal" class="settings-modal-backdrop" aria-hidden="true">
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
  </div>
{login_dialog}
{py_tag}
</body>
</html>
"""


def render_admin_page(theme: str = "dark", palette: str = "original") -> str:
    head = _render_head("FocusPulse — Media Library Admin", theme, palette)
    py_tag = _render_pyscript_tag()
    return f"""{head}
<body class="admin-body">
  <header class="navbar">
    <div class="nav-container">
      <a href="/index.html" class="brand">
        <span class="brand-icon"><i class="fa-solid fa-bolt" aria-hidden="true"></i></span>
        <span class="brand-name">FocusPulse <span class="badge-admin">Admin</span></span>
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


def render_ai_coach_page(theme: str = "dark", palette: str = "original") -> str:
    head = _render_head("FocusBot — FocusPulse", theme, palette)
    ai_card = _render_ai_coach_card()
    py_tag = _render_pyscript_tag()
    return f"""{head}
<body class="chat-page">
  <main class="chat-page-main">
    <div class="chat-page-controls">
      <a href="/" class="btn btn-secondary btn-sm"><i class="fa-solid fa-chevron-left" aria-hidden="true"></i> FocusPulse</a>
      <button id="themeToggle" class="icon-button" aria-label="Toggle theme"><i id="themeIcon" class="fa-solid fa-moon"></i></button>
    </div>
{ai_card}
  </main>
{py_tag}
</body>
</html>
"""


def render_analytics_page(theme: str = "dark", palette: str = "original") -> str:
    head = _render_head("Analytics — FocusPulse", theme, palette)
    navbar = _render_nav("/", "/#timer-demo")
    login_dialog = _render_login_dialog()
    py_tag = _render_pyscript_tag()
    return f"""{head}
<body class="analytics-page">
{navbar}

  <main class="container analytics-main">
    <div class="analytics-heading">
      <div><h1>Analytics</h1><p class="section-desc">Your focus activity over time.</p></div>
      <button id="refreshAnalytics" class="btn btn-secondary btn-sm"><i class="fa-solid fa-rotate" aria-hidden="true"></i> Refresh</button>
    </div>
    <p id="analyticsStatus" role="status">Loading your analytics…</p>
    <section id="analyticsDashboard" hidden>
      <p class="analytics-caption">Last 30 days · Recorded while signed in.</p>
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
