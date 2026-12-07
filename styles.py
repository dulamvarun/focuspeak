"""Focuspeak CSS Stylesheet served directly from Python (iOS Native Design System)."""

CSS_STYLES = """
/* ==========================================================================
   Focuspeak — iOS Native Design System (Dark & Light)
   ========================================================================== */

:root {
  /* Default: iOS Dark (Amber/Yellow Accent) */
  --bg-primary: #000000;
  --bg-elevated: #1c1c1e;
  --bg-card: #1c1c1e;
  --bg-card-hover: #242426;
  --bg-tertiary: #2c2c2e;
  --bg-fill: rgba(120, 120, 128, 0.2);
  --bg-fill-hover: rgba(120, 120, 128, 0.3);
  --bg-segmented: rgba(118, 118, 128, 0.24);
  --bg-segment-active: #636366;
  --nav-bg: rgba(28, 28, 30, 0.78);

  --border-color: rgba(84, 84, 88, 0.48);
  --border-subtle: rgba(255, 255, 255, 0.08);
  --inner-highlight: inset 0 0.5px 0 rgba(255, 255, 255, 0.08);

  --text-main: #ffffff;
  --text-secondary: rgba(235, 235, 245, 0.72);
  --text-muted: rgba(235, 235, 245, 0.52);

  /* Semantic Accents (referenced by SVG charts & client.py) */
  --accent-purple: #ff9f0a;
  --accent-blue: #ff6961;
  --accent-cyan: #64d2ff;
  --accent-green: #30d158;
  --accent-red: #ff453a;
  --accent-orange: #ff9f0a;
  --accent-soft: rgba(255, 159, 10, 0.16);
  --accent-border: rgba(255, 159, 10, 0.36);
  --accent-contrast: #1c1c1e;

  --gradient-brand: linear-gradient(135deg, #ff9f0a 0%, #ff6961 100%);
  --bubble-user-bg: #ff9f0a;
  --bubble-user-text: #1c1c1e;
  --bubble-bot-bg: #2c2c2e;

  --radius-xl: 24px;
  --radius-lg: 20px;
  --radius-md: 12px;
  --radius-sm: 10px;
  --radius-pill: 9999px;

  --shadow-card: 0 1px 2px rgba(0, 0, 0, 0.28), 0 12px 32px rgba(0, 0, 0, 0.36);
  --shadow-sheet: 0 24px 64px rgba(0, 0, 0, 0.65);
  --shadow-capsule: 0 12px 36px rgba(0, 0, 0, 0.55);
  --transition-fast: all 0.18s cubic-bezier(0.25, 0.1, 0.25, 1);

  --font-sans: -apple-system, BlinkMacSystemFont, "SF Pro Text", "SF Pro Display", system-ui, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  --font-display: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", system-ui, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}

/* Warm Parchment / Cream Light Mode */
[data-theme="light"] {
  --bg-primary: #ede2cf;
  --bg-elevated: #f5ecdc;
  --bg-card: #f5ecdc;
  --bg-card-hover: #efe3cf;
  --bg-tertiary: #e4d6be;
  --bg-fill: rgba(110, 82, 48, 0.12);
  --bg-fill-hover: rgba(110, 82, 48, 0.2);
  --bg-segmented: rgba(110, 82, 48, 0.15);
  --bg-segment-active: #f7efe1;
  --nav-bg: rgba(237, 226, 207, 0.88);

  --border-color: rgba(102, 74, 40, 0.18);
  --border-subtle: rgba(102, 74, 40, 0.1);
  --inner-highlight: inset 0 0 0 0 transparent;

  --text-main: #261d14;
  --text-secondary: rgba(38, 29, 20, 0.78);
  --text-muted: rgba(38, 29, 20, 0.58);

  --accent-purple: #c86404;
  --accent-blue: #d9483b;
  --accent-cyan: #0284c7;
  --accent-green: #28a745;
  --accent-red: #ff3b30;
  --accent-orange: #c86404;
  --accent-soft: rgba(200, 100, 4, 0.14);
  --accent-border: rgba(200, 100, 4, 0.34);
  --accent-contrast: #fff9f0;

  --gradient-brand: linear-gradient(135deg, #c86404 0%, #d9483b 100%);
  --bubble-user-bg: #c86404;
  --bubble-user-text: #fff9f0;
  --bubble-bot-bg: #e4d6be;

  --shadow-card: 0 1px 2px rgba(58, 40, 18, 0.06), 0 8px 24px rgba(58, 40, 18, 0.08);
  --shadow-sheet: 0 20px 50px rgba(58, 40, 18, 0.18);
  --shadow-capsule: 0 10px 30px rgba(58, 40, 18, 0.14);
}

#focusGradient stop:nth-child(1) { stop-color: var(--accent-purple); }
#focusGradient stop:nth-child(2) { stop-color: var(--accent-blue); }

/* ==========================================================================
   Base Reset & Typography
   ========================================================================== */

*, *::before, *::after {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

html {
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  text-rendering: optimizeLegibility;
}

body {
  background-color: var(--bg-primary);
  color: var(--text-main);
  font-family: var(--font-sans);
  min-height: 100vh;
  line-height: 1.5;
  overflow-x: hidden;
  padding-bottom: 96px;
  transition: background-color 0.25s ease, color 0.25s ease;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.timer-station-container {
  max-width: 1280px;
}

.gradient-text {
  color: var(--accent-purple);
}

/* iOS Elevated Card Surface (retains .glass-card class for DOM compatibility) */
.glass-card {
  background: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-card), var(--inner-highlight);
  transition: var(--transition-fast);
}

/* ==========================================================================
   iOS Navigation Bar
   ========================================================================== */

.navbar {
  position: sticky;
  top: 0;
  z-index: 100;
  background: var(--nav-bg);
  backdrop-filter: saturate(180%) blur(20px);
  -webkit-backdrop-filter: saturate(180%) blur(20px);
  border-bottom: 0.5px solid var(--border-color);
  padding: 10px 0;
}

.nav-container {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  max-width: 1280px;
  margin: 0 auto;
  padding: 0 20px;
}

.brand {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  text-decoration: none;
  font-family: var(--font-display);
  font-size: 1.0625rem;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: var(--text-main);
  flex-shrink: 0;
}

.brand-icon {
  width: 30px;
  height: 30px;
  background: var(--accent-purple);
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--accent-contrast);
  font-size: 0.85rem;
}

.badge-admin {
  font-size: 0.72rem;
  font-weight: 600;
  padding: 2px 8px;
  background: var(--accent-soft);
  color: var(--accent-purple);
  border-radius: var(--radius-pill);
  margin-left: 6px;
  vertical-align: middle;
}

.nav-links {
  display: flex;
  align-items: center;
  gap: 4px;
}

.nav-links a {
  color: var(--text-muted);
  text-decoration: none;
  font-weight: 500;
  font-size: 0.875rem;
  padding: 6px 12px;
  border-radius: var(--radius-pill);
  transition: var(--transition-fast);
}

.nav-links a:hover {
  color: var(--text-main);
  background: var(--bg-fill);
}

.nav-actions {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-left: auto;
}

.analytics-navigation #loginButton {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 12px;
  border-radius: var(--radius-pill);
  background: var(--bg-fill);
  color: var(--text-main);
  text-decoration: none;
  font-size: 0.84rem;
  font-weight: 600;
  white-space: nowrap;
  transition: var(--transition-fast);
}

.analytics-navigation #loginButton:hover {
  background: var(--bg-fill-hover);
}

.analytics-navigation #loginButton i {
  color: var(--accent-purple);
  font-size: 0.95rem;
}

.analytics-navigation #loginLabel {
  max-width: 150px;
  overflow: hidden;
  text-overflow: ellipsis;
}

/* ==========================================================================
   iOS Buttons & Icon Controls
   ========================================================================== */

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 7px;
  padding: 9px 18px;
  border-radius: var(--radius-pill);
  font-family: inherit;
  font-weight: 600;
  font-size: 0.9rem;
  letter-spacing: -0.01em;
  cursor: pointer;
  border: none;
  text-decoration: none;
  transition: var(--transition-fast);
  -webkit-tap-highlight-color: transparent;
}

.btn:active {
  transform: scale(0.97);
}

.btn-primary {
  background: var(--accent-purple);
  color: var(--accent-contrast);
}

.btn-primary:hover {
  filter: brightness(1.08);
}

.btn-secondary {
  background: var(--bg-fill);
  color: var(--text-main);
}

.btn-secondary:hover {
  background: var(--bg-fill-hover);
}

.btn-tonal {
  background: var(--accent-soft);
  color: var(--accent-purple);
}

.btn-tonal:hover {
  filter: brightness(1.1);
}

.btn-danger {
  background: rgba(255, 69, 58, 0.14);
  color: var(--accent-red);
}

.btn-danger:hover {
  background: rgba(255, 69, 58, 0.22);
}

.btn-sm {
  padding: 6px 13px;
  font-size: 0.82rem;
}

.btn-lg {
  padding: 12px 24px;
  font-size: 0.96rem;
}

.btn-block {
  width: 100%;
  border-radius: var(--radius-md);
  padding: 12px 18px;
}

.icon-button {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: var(--bg-fill);
  border: none;
  color: var(--text-main);
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 0.86rem;
  transition: var(--transition-fast);
}

.icon-button:hover {
  background: var(--bg-fill-hover);
}

.icon-button:active {
  transform: scale(0.94);
}

/* ==========================================================================
   Compact iOS Workspace Header
   ========================================================================== */

.workspace-header-section {
  padding: 24px 0 14px;
}

.workspace-topbar {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 16px;
  flex-wrap: wrap;
}

.workspace-title {
  font-family: var(--font-display);
  font-size: 2rem;
  font-weight: 700;
  letter-spacing: -0.03em;
  line-height: 1.15;
  color: var(--text-main);
}

.workspace-subtitle {
  margin-top: 4px;
  font-size: 0.92rem;
  color: var(--text-muted);
}

.workspace-actions {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}

/* ==========================================================================
   Three-Column iOS Bento Workspace
   ========================================================================== */

.timer-section {
  padding: 8px 0 36px;
}

.timer-layout-wrapper {
  display: grid;
  grid-template-columns: minmax(280px, 1fr) minmax(340px, 1.18fr) minmax(300px, 1.05fr);
  gap: 16px;
  align-items: stretch;
}

.tasks-sidebar,
.timer-card,
.ai-card {
  padding: 20px;
  display: flex;
  flex-direction: column;
  min-width: 0;
}

.timer-card {
  justify-content: space-between;
  text-align: center;
}

.shortcuts-strip {
  display: flex;
  align-items: center;
  justify-content: center;
  flex-wrap: wrap;
  gap: 8px 14px;
  margin-top: 14px;
  font-size: 0.78rem;
  color: var(--text-muted);
}

.shortcuts-strip kbd {
  display: inline-block;
  padding: 2px 7px;
  margin-right: 4px;
  border-radius: 6px;
  background: var(--bg-fill);
  border: 1px solid var(--border-color);
  color: var(--text-main);
  font-family: inherit;
  font-size: 0.72rem;
  font-weight: 600;
}

/* ==========================================================================
   Focus Tasks (iOS Reminders Style)
   ========================================================================== */

.tasks-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 14px;
}

.tasks-title-wrap {
  display: flex;
  align-items: center;
  gap: 10px;
}

.tasks-icon {
  width: 28px;
  height: 28px;
  border-radius: 7px;
  background: var(--accent-soft);
  color: var(--accent-purple);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.8rem;
}

.tasks-title {
  font-size: 1.05rem;
  font-weight: 600;
  letter-spacing: -0.015em;
  color: var(--text-main);
}

.tasks-counter {
  font-size: 0.78rem;
  font-weight: 600;
  font-variant-numeric: tabular-nums;
  color: var(--text-muted);
  background: var(--bg-fill);
  padding: 3px 10px;
  border-radius: var(--radius-pill);
}

.task-input-form {
  display: flex;
  gap: 8px;
  margin-bottom: 12px;
}

.task-input {
  flex: 1;
  min-width: 0;
  padding: 9px 14px;
  border-radius: var(--radius-md);
  background: var(--bg-fill);
  border: 1px solid transparent;
  color: var(--text-main);
  font-family: inherit;
  font-size: 0.88rem;
  outline: none;
  transition: var(--transition-fast);
}

.task-input:focus {
  border-color: var(--accent-purple);
  background: var(--bg-tertiary);
}

.task-input::placeholder {
  color: var(--text-muted);
}

.task-add-btn {
  width: 38px;
  height: 38px;
  padding: 0;
  border-radius: var(--radius-md);
  flex-shrink: 0;
}

/* iOS UISegmentedControl */
.tasks-filter-bar,
.timer-modes {
  display: flex;
  gap: 2px;
  padding: 3px;
  background: var(--bg-segmented);
  border-radius: var(--radius-sm);
}

.tasks-filter-bar {
  margin-bottom: 12px;
}

.task-filter-btn,
.mode-tab {
  flex: 1;
  padding: 6px 8px;
  font-family: inherit;
  font-size: 0.8rem;
  font-weight: 600;
  border: none;
  background: transparent;
  color: var(--text-muted);
  border-radius: 7px;
  cursor: pointer;
  transition: var(--transition-fast);
  text-align: center;
  white-space: nowrap;
}

.task-filter-btn:hover,
.mode-tab:hover {
  color: var(--text-main);
}

.task-filter-btn.active,
.mode-tab.active {
  background: var(--bg-segment-active);
  color: var(--text-main);
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.22), 0 1px 1px rgba(0, 0, 0, 0.08);
}

.tasks-list {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 2px;
  overflow-y: auto;
  max-height: 310px;
  min-height: 180px;
  flex: 1;
  scrollbar-width: thin;
  scrollbar-color: var(--border-color) transparent;
}

.task-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 9px 8px;
  border-radius: 10px;
  border-bottom: 0.5px solid var(--border-subtle);
  transition: var(--transition-fast);
  word-break: break-word;
}

.task-item:last-child {
  border-bottom: none;
}

.task-item:hover {
  background: var(--bg-fill);
}

.task-item.completed {
  opacity: 0.6;
}

.task-checkbox-btn {
  width: 21px;
  height: 21px;
  border-radius: 50%;
  border: 1.75px solid var(--text-muted);
  background: transparent;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  transition: var(--transition-fast);
  color: transparent;
  font-size: 0.65rem;
}

.task-checkbox-btn:hover {
  border-color: var(--accent-purple);
}

.task-item.completed .task-checkbox-btn {
  background: var(--accent-purple);
  border-color: var(--accent-purple);
  color: var(--accent-contrast);
}

.task-text {
  flex: 1;
  font-size: 0.88rem;
  color: var(--text-main);
  line-height: 1.38;
  cursor: pointer;
  user-select: none;
}

.task-item.completed .task-text {
  text-decoration: line-through;
  color: var(--text-muted);
}

.task-edit-input {
  flex: 1;
  font-size: 0.88rem;
  color: var(--text-main);
  background: var(--bg-tertiary);
  border: 1px solid var(--accent-purple);
  border-radius: 8px;
  padding: 4px 8px;
  outline: none;
  font-family: inherit;
}

.task-actions {
  display: flex;
  gap: 2px;
  opacity: 0.65;
  transition: var(--transition-fast);
  flex-shrink: 0;
}

.task-item:hover .task-actions {
  opacity: 1;
}

.task-action-btn {
  width: 26px;
  height: 26px;
  border-radius: 6px;
  border: none;
  background: transparent;
  color: var(--text-muted);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.75rem;
  transition: var(--transition-fast);
}

.task-action-btn.btn-edit:hover {
  color: var(--accent-purple);
  background: var(--accent-soft);
}

.task-action-btn.btn-delete:hover {
  color: var(--accent-red);
  background: rgba(255, 69, 58, 0.14);
}

.tasks-empty {
  text-align: center;
  padding: 40px 12px;
  color: var(--text-muted);
  font-size: 0.85rem;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  margin: auto 0;
}

.tasks-empty i {
  font-size: 1.5rem;
  color: var(--text-muted);
  opacity: 0.6;
}

.tasks-footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-top: 12px;
  padding-top: 10px;
  border-top: 0.5px solid var(--border-color);
  font-size: 0.78rem;
  color: var(--text-muted);
}

.btn-clear-done {
  border: none;
  background: transparent;
  color: var(--accent-purple);
  font-family: inherit;
  font-size: 0.78rem;
  font-weight: 500;
  cursor: pointer;
}

.btn-clear-done:hover {
  text-decoration: underline;
}

/* ==========================================================================
   Pomodoro Timer Card (Apple Clock / Activity Ring Style)
   ========================================================================== */

.timer-card-top {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 24px;
}

.timer-card-top .timer-modes {
  flex: 1;
}

.timer-settings-btn {
  flex-shrink: 0;
}

.timer-circle-wrap {
  position: relative;
  width: 220px;
  height: 220px;
  margin: 4px auto 24px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.progress-ring {
  transform: rotate(-90deg);
}

.progress-ring-bg {
  stroke: var(--bg-fill);
}

.progress-ring-fg {
  stroke: var(--accent-purple);
  stroke-dasharray: 596.9;
  stroke-dashoffset: 0;
  stroke-linecap: round;
  transition: stroke-dashoffset 0.5s linear, stroke 0.2s ease;
}

.timer-center-info {
  position: absolute;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 2px;
}

.time-text {
  font-family: var(--font-display);
  font-size: 3.15rem;
  font-weight: 600;
  font-variant-numeric: tabular-nums;
  letter-spacing: -0.03em;
  line-height: 1.05;
  color: var(--text-main);
}

.session-label {
  font-size: 0.82rem;
  font-weight: 500;
  color: var(--text-muted);
}

.timer-controls {
  display: flex;
  justify-content: center;
  gap: 10px;
  margin-bottom: 22px;
}

.timer-controls .btn {
  min-width: 118px;
}

.quick-stats {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  background: var(--bg-fill);
  border-radius: var(--radius-md);
  overflow: hidden;
}

.stat-box {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 12px 8px;
  position: relative;
}

.stat-box:first-child::after {
  content: "";
  position: absolute;
  right: 0;
  top: 20%;
  bottom: 20%;
  width: 0.5px;
  background: var(--border-color);
}

.stat-num {
  font-family: var(--font-display);
  font-size: 1.35rem;
  font-weight: 600;
  font-variant-numeric: tabular-nums;
  color: var(--text-main);
}

.stat-text {
  font-size: 0.75rem;
  font-weight: 500;
  color: var(--text-muted);
}

/* ==========================================================================
   AI Study Coach (iMessage Style)
   ========================================================================== */

.ai-coach-header {
  display: flex;
  align-items: center;
  gap: 11px;
  margin-bottom: 12px;
  padding-bottom: 12px;
  border-bottom: 0.5px solid var(--border-color);
}

.ai-avatar {
  width: 38px;
  height: 38px;
  border-radius: 50%;
  background: var(--gradient-brand);
  display: flex;
  align-items: center;
  justify-content: center;
  color: #ffffff;
  font-size: 0.95rem;
  flex-shrink: 0;
}

.ai-header-meta {
  min-width: 0;
}

.ai-name {
  font-size: 1rem;
  font-weight: 600;
  letter-spacing: -0.015em;
  line-height: 1.25;
}

.ai-status {
  font-size: 0.78rem;
  color: var(--text-muted);
  display: flex;
  align-items: center;
  gap: 6px;
}

.status-dot {
  width: 7px;
  height: 7px;
  background: var(--accent-green);
  border-radius: 50%;
  display: inline-block;
}

.ai-bubble {
  padding: 4px 2px;
  font-size: 0.88rem;
  margin-bottom: 12px;
  height: 255px;
  max-height: 280px;
  overflow-y: auto !important;
  overflow-x: hidden;
  word-break: break-word;
  line-height: 1.5;
  display: flex;
  flex-direction: column;
  gap: 8px;
  flex: 1;
  scrollbar-width: thin;
  scrollbar-color: var(--border-color) transparent;
}

.ai-msg {
  display: flex;
  flex-direction: column;
  gap: 3px;
}

.ai-msg-user {
  align-self: flex-end;
  background: var(--bubble-user-bg);
  color: var(--bubble-user-text);
  padding: 9px 14px;
  border-radius: 18px 18px 4px 18px;
  max-width: 84%;
  font-size: 0.88rem;
}

.ai-msg-user-label {
  display: none;
}

.ai-msg-bot {
  align-self: flex-start;
  background: var(--bubble-bot-bg);
  color: var(--text-main);
  padding: 10px 14px;
  border-radius: 18px 18px 18px 4px;
  max-width: 92%;
  font-size: 0.88rem;
}

.ai-msg-bot-label {
  font-size: 0.7rem;
  font-weight: 600;
  color: var(--text-muted);
  margin-bottom: 2px;
  display: flex;
  align-items: center;
  gap: 5px;
}

.ai-actions {
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
  margin-bottom: 10px;
}

.ai-chat-form {
  margin-top: auto;
}

.ai-input-wrapper {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 4px 4px 4px 14px;
  background: var(--bg-fill);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-pill);
  transition: var(--transition-fast);
}

.ai-input-wrapper:focus-within {
  border-color: var(--accent-purple);
  background: var(--bg-tertiary);
}

.ai-chat-input {
  flex: 1;
  min-width: 0;
  background: transparent;
  border: none;
  color: var(--text-main);
  font-family: inherit;
  font-size: 0.88rem;
  padding: 6px 0;
  outline: none;
}

.ai-chat-input::placeholder {
  color: var(--text-muted);
}

.ai-send-btn {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  border: none;
  background: var(--accent-purple);
  color: var(--accent-contrast);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 0.82rem;
  cursor: pointer;
  flex-shrink: 0;
  transition: var(--transition-fast);
}

.ai-send-btn:hover {
  filter: brightness(1.1);
}

.ai-send-btn:disabled {
  opacity: 0.45;
  cursor: not-allowed;
}

/* ==========================================================================
   Floating Now Playing Capsule (Dynamic Island / Apple Music Mini-Player)
   ========================================================================== */

.floating-capsule-player {
  position: fixed;
  bottom: max(16px, env(safe-area-inset-bottom));
  right: 16px;
  z-index: 1000;
  display: flex;
  align-items: center;
  justify-content: flex-end;
  pointer-events: none;
}

.capsule-cd-icon {
  width: 54px;
  height: 54px;
  border-radius: 50%;
  border: 0.5px solid var(--border-color);
  background: var(--accent-purple);
  color: var(--accent-contrast);
  box-shadow: var(--shadow-capsule);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
  flex-shrink: 0;
  cursor: pointer;
  pointer-events: auto;
  position: relative;
  z-index: 5;
  transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1), filter 0.18s ease;
}

.capsule-cd-icon:hover {
  transform: scale(1.04);
}

.capsule-cd-icon:active {
  transform: scale(0.92);
}

.capsule-track {
  overflow: hidden;
  padding: 16px 0 26px 20px;
  margin: -16px -27px -26px -20px;
  pointer-events: none;
}

.capsule-body {
  display: flex;
  align-items: center;
  gap: 8px;
  height: 54px;
  width: min(355px, calc(100vw - 59px));
  padding: 6px 35px 6px 8px;
  border-radius: 9999px 0 0 9999px;
  background: var(--bg-elevated);
  border: 0.5px solid var(--border-color);
  border-right: none;
  box-shadow: 0 8px 22px rgba(0, 0, 0, 0.28), var(--inner-highlight);
  pointer-events: auto;
  transform: translate3d(0, 0, 0);
  will-change: transform;
  transition: transform 0.36s cubic-bezier(0.22, 1, 0.36, 1);
}

.capsule-picker {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  flex: 1;
  min-width: 0;
  padding: 5px 10px;
  border-radius: var(--radius-pill);
  background: var(--bg-fill);
  border: 1px solid var(--border-subtle);
  transition: background 0.18s ease, border-color 0.18s ease;
}

.capsule-picker:hover,
.capsule-picker:focus-within {
  background: var(--bg-fill-hover);
  border-color: var(--accent-border);
}

.capsule-track-info {
  display: flex;
  flex-direction: column;
  min-width: 0;
}

.capsule-title {
  font-weight: 600;
  font-size: 0.84rem;
  color: var(--text-main);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.capsule-sub {
  font-size: 0.72rem;
  color: var(--text-muted);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.capsule-picker-chevron {
  font-size: 0.72rem;
  color: var(--text-muted);
  flex-shrink: 0;
  transition: var(--transition-fast);
}

.capsule-picker:hover .capsule-picker-chevron {
  color: var(--accent-purple);
}

.capsule-select-overlay {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  opacity: 0;
  cursor: pointer;
  z-index: 2;
}

.capsule-select-overlay option,
.capsule-select-overlay optgroup {
  background: var(--bg-elevated);
  color: var(--text-main);
}

.capsule-controls {
  position: relative;
  z-index: 3;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  gap: 6px;
}

.capsule-play-btn {
  width: 38px;
  height: 38px;
  border-radius: 50%;
  background: var(--bg-fill);
  border: none;
  color: var(--text-main);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.9rem;
  cursor: pointer;
  transition: var(--transition-fast);
}

.capsule-play-btn:hover {
  background: var(--bg-fill-hover);
}

.floating-capsule-player.minimized .capsule-body {
  transform: translate3d(100%, 0, 0);
  pointer-events: none;
  transition: transform 0.36s cubic-bezier(0.4, 0, 0.2, 1);
}

/* ==========================================================================
   Focus Mode Overlay
   ========================================================================== */

.focus-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.86);
  backdrop-filter: saturate(180%) blur(28px);
  -webkit-backdrop-filter: saturate(180%) blur(28px);
  display: flex;
  flex-direction: column;
  opacity: 0;
  visibility: hidden;
  transition: opacity 0.25s ease, visibility 0.25s ease;
  z-index: 2000;
  overflow: hidden;
}

[data-theme="light"] .focus-overlay {
  background: rgba(237, 226, 207, 0.92);
}

.focus-overlay.active {
  opacity: 1;
  visibility: visible;
}

.focus-overlay.active ~ .floating-capsule-player {
  z-index: 2100;
}

.focus-top-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 8px;
  padding: 14px 20px;
  flex-shrink: 0;
}

.focus-panel-toggles {
  display: flex;
  gap: 8px;
}

.focus-panel-btn.panel-active {
  background: var(--accent-purple);
  color: var(--accent-contrast);
}

.focus-inner {
  display: flex;
  flex-direction: column;
  flex: 1 1 auto;
  min-height: 0;
  width: 100%;
}

.focus-content {
  flex: 1 1 0;
  min-height: 0;
  display: flex;
  gap: 16px;
  align-items: center;
  justify-content: center;
  padding: 12px 20px 24px;
  overflow: hidden;
}

.focus-content .timer-card {
  flex: 0 0 auto;
  width: min(460px, 92vw);
  max-height: 100%;
}

.focus-content.has-tasks .timer-card,
.focus-content.has-ai .timer-card {
  flex: 1 1 320px;
  width: auto;
  max-width: 460px;
}

.focus-content .tasks-sidebar,
.focus-content .ai-card {
  flex: 1 1 300px;
  max-width: 360px;
  height: 100%;
  overflow-y: auto;
  display: none;
}

.focus-content .tasks-sidebar.focus-visible,
.focus-content .ai-card.focus-visible {
  display: flex;
  flex-direction: column;
}

.focus-overlay .time-text {
  font-size: 3.6rem;
}

.focus-overlay .progress-ring-fg {
  stroke: url(#focusGradient);
}

/* ==========================================================================
   iOS Sheets & Dialogs (Timer Settings & Auth)
   ========================================================================== */

.settings-modal-backdrop {
  position: fixed;
  inset: 0;
  z-index: 3000;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(0, 0, 0, 0.48);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  opacity: 0;
  visibility: hidden;
  transition: opacity 0.22s ease, visibility 0.22s ease;
}

.settings-modal-backdrop.open {
  opacity: 1;
  visibility: visible;
}

.settings-modal,
.login-dialog {
  background: var(--bg-elevated);
  border: 0.5px solid var(--border-color);
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-sheet), var(--inner-highlight);
  padding: 22px;
  width: min(390px, 92vw);
  color: var(--text-main);
}

.settings-modal {
  display: flex;
  flex-direction: column;
  gap: 16px;
  transform: scale(0.96);
  transition: transform 0.22s cubic-bezier(0.25, 0.1, 0.25, 1);
}

.settings-modal-backdrop.open .settings-modal {
  transform: scale(1);
}

.login-dialog {
  margin: auto;
}

.login-dialog::backdrop {
  background: rgba(0, 0, 0, 0.48);
  backdrop-filter: blur(12px);
}

.login-dialog form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.dialog-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

.dialog-header h3,
.settings-title {
  font-size: 1.08rem;
  font-weight: 600;
  letter-spacing: -0.015em;
}

.ios-grouped-fields {
  background: var(--bg-tertiary);
  border-radius: var(--radius-md);
  border: 0.5px solid var(--border-color);
  overflow: hidden;
}

.settings-label {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 11px 14px;
  font-size: 0.88rem;
  font-weight: 500;
  color: var(--text-main);
  border-bottom: 0.5px solid var(--border-color);
}

.settings-label:last-child {
  border-bottom: none;
}

.settings-label span {
  flex-shrink: 0;
  color: var(--text-secondary);
}

.settings-input {
  flex: 1;
  min-width: 0;
  background: transparent;
  border: none;
  color: var(--text-main);
  font-family: inherit;
  font-size: 0.92rem;
  font-weight: 500;
  text-align: right;
  outline: none;
}

.settings-input::placeholder {
  color: var(--text-muted);
}

.settings-error,
#loginError {
  color: var(--accent-red);
  font-size: 0.82rem;
}

#authMessage {
  color: var(--accent-green);
  font-size: 0.82rem;
}

.settings-actions {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

/* ==========================================================================
   Study With Me Split Screen
   ========================================================================== */

.study-split {
  position: fixed;
  inset: 0;
  z-index: 2200;
  padding: 16px;
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  grid-template-rows: minmax(0, 1fr);
  gap: 16px;
  background: var(--bg-primary);
  overflow: hidden;
}

.study-video-panel {
  align-self: stretch;
  height: 100%;
  padding: 18px;
  min-width: 0;
  min-height: 0;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.study-heading {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

.study-heading h2 {
  font-size: 1.05rem;
  font-weight: 600;
  overflow-wrap: anywhere;
}

.study-heading-actions {
  display: flex;
  gap: 8px;
  flex-shrink: 0;
}

.study-screen {
  flex: 1;
  min-height: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #000000;
  border-radius: var(--radius-md);
  overflow: hidden;
}

.study-screen :is(iframe, video) {
  width: 100%;
  height: 100%;
  border: 0;
  object-fit: contain;
}

#studyVideoError {
  font-size: 0.84rem;
  color: var(--text-muted);
}

#studyVideoFallback {
  color: var(--accent-purple);
  font-size: 0.86rem;
  font-weight: 500;
}

.study-timer-slot {
  min-width: 0;
  min-height: 0;
  display: flex;
  align-items: stretch;
  justify-content: center;
}

.study-timer-slot .timer-card {
  width: 100%;
  max-width: none;
  max-height: 100%;
  min-width: 0;
  padding: 24px;
}

.study-timer-slot .time-text {
  font-size: 3.5rem;
}

.study-timer-slot .progress-ring-fg {
  stroke: url(#focusGradient);
}

body.study-open {
  overflow: hidden !important;
}

body.study-open #miniPlayer {
  z-index: 2300;
}

/* ==========================================================================
   Admin Portal (iOS Grouped Settings / Library)
   ========================================================================== */

.admin-container {
  padding-top: 28px;
  padding-bottom: 56px;
}

.supabase-banner {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  padding: 18px 22px;
  margin-bottom: 20px;
}

.banner-left {
  display: flex;
  align-items: center;
  gap: 14px;
}

.banner-left h3 {
  font-size: 1.05rem;
  font-weight: 600;
}

.banner-left p {
  font-size: 0.84rem;
  color: var(--text-muted);
}

.supabase-logo {
  width: 40px;
  height: 40px;
  background: rgba(48, 209, 88, 0.14);
  color: var(--accent-green);
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.15rem;
}

.status-badge {
  padding: 5px 12px;
  background: rgba(48, 209, 88, 0.14);
  color: var(--accent-green);
  border-radius: var(--radius-pill);
  font-size: 0.8rem;
  font-weight: 600;
}

.admin-stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 14px;
  margin-bottom: 20px;
}

.stat-card {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 18px 20px;
}

.stat-card h4 {
  font-family: var(--font-display);
  font-size: 1.5rem;
  font-weight: 600;
  font-variant-numeric: tabular-nums;
}

.stat-card p {
  font-size: 0.82rem;
  color: var(--text-muted);
}

.stat-icon {
  width: 42px;
  height: 42px;
  border-radius: 11px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.1rem;
}

.icon-purple { background: var(--accent-soft); color: var(--accent-purple); }
.icon-blue { background: rgba(94, 92, 230, 0.14); color: var(--accent-blue); }
.icon-green { background: rgba(48, 209, 88, 0.14); color: var(--accent-green); }

.admin-content-grid {
  display: grid;
  grid-template-columns: 360px 1fr;
  gap: 18px;
}

.form-card,
.table-card {
  padding: 22px;
}

.card-header {
  margin-bottom: 18px;
}

.card-header.flex-between {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

.card-header h3 {
  font-size: 1.08rem;
  font-weight: 600;
  margin-bottom: 2px;
}

.card-header p {
  font-size: 0.84rem;
  color: var(--text-muted);
}

.form-group {
  margin-bottom: 14px;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.form-group label {
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--text-muted);
}

.form-group input,
.form-group select {
  width: 100%;
  padding: 10px 12px;
  border-radius: var(--radius-sm);
  background: var(--bg-fill);
  border: 1px solid var(--border-color);
  color: var(--text-main);
  font-family: inherit;
  font-size: 0.88rem;
  outline: none;
}

.form-group input:focus,
.form-group select:focus {
  border-color: var(--accent-purple);
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
}

.form-feedback {
  margin-top: 10px;
  font-size: 0.84rem;
  text-align: center;
}

.form-feedback.success { color: var(--accent-green); }
.form-feedback.error { color: var(--accent-red); }

.table-responsive {
  overflow-x: auto;
}

.admin-table {
  width: 100%;
  border-collapse: collapse;
  text-align: left;
  font-size: 0.88rem;
}

.admin-table th {
  padding: 10px 12px;
  border-bottom: 0.5px solid var(--border-color);
  color: var(--text-muted);
  font-weight: 600;
  font-size: 0.76rem;
  text-transform: uppercase;
  letter-spacing: 0.04em;
}

.admin-table td {
  padding: 12px;
  border-bottom: 0.5px solid var(--border-subtle);
}

.badge-type {
  padding: 3px 9px;
  border-radius: var(--radius-pill);
  font-size: 0.75rem;
  font-weight: 600;
}

.badge-audio { background: var(--accent-soft); color: var(--accent-purple); }
.badge-video { background: rgba(94, 92, 230, 0.14); color: var(--accent-blue); }

.category-pill {
  padding: 2px 8px;
  background: var(--bg-fill);
  border-radius: 6px;
  font-size: 0.78rem;
  color: var(--text-secondary);
}

/* ==========================================================================
   Standalone AI Coach & Timer Pages
   ========================================================================== */

.chat-page,
.timer-page {
  padding-bottom: 0;
}

.chat-page-main,
.timer-page-main {
  margin: auto;
  padding: 16px 20px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.chat-page-main {
  width: min(820px, 100%);
  height: 100dvh;
}

.timer-page-main {
  width: min(520px, 100%);
  min-height: 100dvh;
}

.timer-page .timer-card {
  width: 100%;
  max-width: none;
  margin: auto 0 0;
}

.timer-page .shortcuts-strip {
  margin: 4px 0 auto;
}

.chat-page-controls {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.chat-page .ai-card {
  flex: 1;
  min-height: 0;
  width: 100%;
  max-width: none;
}

.chat-page .ai-bubble {
  flex: 1;
  min-height: 80px;
  max-height: none;
}

/* ==========================================================================
   Personal Analytics (Apple Health / Screen Time Style)
   ========================================================================== */

.analytics-main {
  padding-top: 28px;
  padding-bottom: 48px;
}

.analytics-heading {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 16px;
  margin-bottom: 18px;
}

.analytics-actions {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}

.analytics-goal-card {
  padding: 18px 20px;
  margin-bottom: 16px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.goal-card-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
}

.goal-card-top h2 {
  font-size: 1.02rem;
  font-weight: 600;
}

.goal-progress-sub {
  color: var(--text-muted);
  font-size: 0.84rem;
  margin-top: 2px;
}

.streak-badges {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}

.streak-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 12px;
  border-radius: var(--radius-pill);
  background: var(--accent-soft);
  border: 1px solid var(--accent-border);
  font-size: 0.82rem;
  color: var(--text-main);
}

.streak-pill i {
  color: var(--accent-purple);
}

.goal-progress-track {
  width: 100%;
  height: 10px;
  border-radius: var(--radius-pill);
  background: var(--bg-fill);
  overflow: hidden;
}

.goal-progress-fill {
  height: 100%;
  width: 0%;
  border-radius: var(--radius-pill);
  background: var(--gradient-brand);
  transition: width 0.3s ease;
}

.goal-controls {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
  font-size: 0.84rem;
  color: var(--text-secondary);
}

.goal-input {
  width: 82px;
  padding: 6px 10px;
  text-align: center;
  background: var(--bg-fill);
  border-radius: var(--radius-sm);
}

.analytics-heading h1 {
  font-family: var(--font-display);
  font-size: 2rem;
  font-weight: 700;
  letter-spacing: -0.03em;
}

.section-desc {
  color: var(--text-muted);
  font-size: 0.92rem;
}

#analyticsStatus {
  color: var(--text-muted);
  font-size: 0.9rem;
  margin-bottom: 18px;
}

.analytics-caption {
  color: var(--text-muted);
  font-size: 0.82rem;
  margin: 14px 0;
}

@keyframes skeletonShimmer {
  0% { opacity: 0.42; }
  50% { opacity: 0.82; }
  100% { opacity: 0.42; }
}

.task-skeleton {
  height: 40px;
  border-radius: var(--radius-md);
  background: var(--bg-fill);
  animation: skeletonShimmer 1.3s ease-in-out infinite;
}

.floating-capsule-player.is-loading .capsule-title,
.floating-capsule-player.is-loading .capsule-sub {
  color: transparent;
  background: var(--bg-fill-hover);
  border-radius: 6px;
  animation: skeletonShimmer 1.3s ease-in-out infinite;
}

.floating-capsule-player.is-loading .capsule-title {
  width: 118px;
  margin-bottom: 4px;
}

.floating-capsule-player.is-loading .capsule-sub {
  width: 78px;
}

.analytics-guest-callout {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
  padding: 12px 16px;
  margin-bottom: 14px;
  background: var(--accent-soft);
  border-color: var(--accent-border);
  font-size: 0.86rem;
}

.analytics-guest-callout span {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: var(--text-main);
}

.analytics-guest-callout i {
  color: var(--accent-purple);
}

#analyticsDashboard.is-loading .analytics-summary strong,
#analyticsDashboard.is-loading .goal-progress-sub,
#analyticsDashboard.is-loading .streak-pill,
#analyticsDashboard.is-loading .analytics-chart svg,
#analyticsDashboard.is-loading .analytics-balance,
#analyticsDashboard.is-loading #analyticsBalanceLabel {
  color: transparent;
  background: var(--bg-fill);
  border-radius: var(--radius-sm);
  animation: skeletonShimmer 1.3s ease-in-out infinite;
}

#analyticsDashboard.is-loading .analytics-chart svg {
  min-height: 170px;
}

.analytics-summary {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 14px;
  margin-bottom: 18px;
}

.analytics-summary article {
  padding: 18px 20px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.analytics-summary span {
  font-size: 0.82rem;
  font-weight: 500;
  color: var(--text-muted);
}

.analytics-summary strong {
  font-family: var(--font-display);
  font-size: 1.7rem;
  font-weight: 600;
  font-variant-numeric: tabular-nums;
  letter-spacing: -0.02em;
}

.analytics-charts {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 16px;
}

.analytics-chart {
  padding: 20px;
  min-width: 0;
}

.analytics-chart h2 {
  font-size: 1.02rem;
  font-weight: 600;
  letter-spacing: -0.01em;
}

.analytics-chart p {
  color: var(--text-muted);
  font-size: 0.82rem;
  margin: 4px 0 12px;
}

.analytics-chart svg {
  width: 100%;
  height: auto;
  display: block;
  margin-top: 12px;
}

.analytics-legend {
  display: flex;
  gap: 16px;
  font-size: 0.78rem;
  color: var(--text-muted);
  flex-wrap: wrap;
}

.analytics-legend span {
  display: inline-flex;
  align-items: center;
  gap: 6px;
}

.analytics-legend i {
  width: 9px;
  height: 9px;
  display: inline-block;
  border-radius: 3px;
}

.legend-focus { background: var(--accent-purple); }
.legend-break { background: var(--accent-cyan); }

.analytics-balance {
  position: relative;
  width: 164px;
  height: 164px;
  border-radius: 50%;
  margin: 22px auto 14px;
}

.analytics-balance::after {
  content: "";
  position: absolute;
  inset: 26px;
  border-radius: 50%;
  background: var(--bg-card);
}

#analyticsBalanceLabel {
  text-align: center;
  font-weight: 500;
  color: var(--text-secondary);
}

.analytics-details {
  padding: 18px 20px;
  margin-top: 16px;
}

.analytics-details summary {
  cursor: pointer;
  font-weight: 600;
  font-size: 0.92rem;
}

.analytics-table-wrap {
  overflow-x: auto;
}

.analytics-details table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 14px;
  font-size: 0.85rem;
}

.analytics-details :is(th, td) {
  text-align: left;
  padding: 10px 8px;
  border-bottom: 0.5px solid var(--border-color);
  white-space: nowrap;
  font-variant-numeric: tabular-nums;
}

/* ==========================================================================
   Markdown Formatting inside FocusBot Bubbles
   ========================================================================== */

.ai-markdown { min-width: 0; overflow-wrap: anywhere; }
.ai-markdown > :first-child { margin-top: 0; }
.ai-markdown > :last-child { margin-bottom: 0; }
.ai-markdown :is(p, ul, ol, pre, blockquote, table) { margin: 0.6em 0; }
.ai-markdown :is(h1, h2, h3, h4, h5, h6) { margin: 0.9em 0 0.35em; font-size: 1.05em; line-height: 1.35; }
.ai-markdown :is(ul, ol) { padding-left: 1.35em; }
.ai-markdown li { margin: 0.2em 0; }
.ai-markdown pre { max-width: 100%; overflow-x: auto; padding: 10px; border: 0.5px solid var(--border-color); border-radius: 8px; background: var(--bg-primary); white-space: pre; }
.ai-markdown code, .ai-markdown code * { font-family: ui-monospace, "SF Mono", Consolas, monospace; font-size: 0.88em; }
.ai-markdown :not(pre) > code { padding: 0.1em 0.35em; border-radius: 4px; background: var(--bg-fill); }
.ai-markdown .ai-markdown-fallback { white-space: pre-wrap; }
.ai-markdown blockquote { padding-left: 10px; border-left: 2.5px solid var(--accent-purple); color: var(--text-muted); }
.ai-markdown a { color: var(--accent-purple); text-decoration: underline; }
.ai-markdown table { display: block; max-width: 100%; overflow-x: auto; border-collapse: collapse; }
.ai-markdown :is(th, td) { padding: 5px 8px; border: 0.5px solid var(--border-color); }
.ai-markdown hr { border: 0; border-top: 0.5px solid var(--border-color); margin: 0.8em 0; }

/* ==========================================================================
   Footer & Utilities
   ========================================================================== */

.footer {
  padding: 20px 0 10px;
  text-align: center;
}

.copyright {
  color: var(--text-muted);
  font-size: 0.78rem;
}

.footer-link,
.footer-admin-link {
  color: var(--text-muted);
  text-decoration: none;
}

.footer-link:hover,
.footer-admin-link:hover {
  color: var(--accent-purple);
}

.hidden,
[hidden] {
  display: none !important;
}

/* ==========================================================================
   Responsive Breakpoints
   ========================================================================== */

@media (max-width: 1080px) {
  .timer-layout-wrapper {
    grid-template-columns: 1fr;
    max-width: 560px;
    margin: 0 auto;
  }
}

@media (max-width: 900px) {
  .admin-content-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 860px) {
  .focus-content {
    flex-direction: column;
    align-items: stretch;
    justify-content: flex-start;
    overflow-y: auto;
    padding: 12px;
  }

  .focus-content .tasks-sidebar,
  .focus-content .ai-card,
  .focus-content .timer-card {
    flex: unset;
    width: 100%;
    max-width: 100%;
    height: auto;
    max-height: none;
  }

  .study-split {
    grid-template-columns: 1fr;
    grid-template-rows: auto auto;
    align-content: start;
    bottom: 84px;
    box-shadow: 0 84px 0 var(--bg-primary);
    overflow-y: auto;
    padding: 12px;
  }

  .study-screen {
    flex: none;
    aspect-ratio: 16 / 9;
  }

  .study-video-panel {
    min-height: 260px;
    height: auto;
  }
}

@media (max-width: 700px) {
  .analytics-summary {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .analytics-charts {
    grid-template-columns: 1fr;
  }

  .workspace-title,
  .analytics-heading h1 {
    font-size: 1.65rem;
  }
}

@media (max-width: 640px) {
  .nav-container {
    flex-wrap: wrap;
    gap: 8px;
    padding: 0 14px;
  }

  .nav-links {
    order: 3;
    width: 100%;
    justify-content: center;
    padding-top: 4px;
    border-top: 0.5px solid var(--border-subtle);
  }

  .analytics-navigation #loginLabel {
    max-width: 92px;
  }
}

@media (prefers-reduced-motion: reduce) {
  *:not(.capsule-body):not(.capsule-cd-icon) {
    scroll-behavior: auto !important;
    transition: none !important;
  }
}
"""


def get_stylesheet() -> bytes:
    return CSS_STYLES.encode("utf-8")
