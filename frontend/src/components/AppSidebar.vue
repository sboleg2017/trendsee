<template>
  <aside class="sidebar">
    <div class="sidebar__logo">
      <svg width="28" height="28" viewBox="0 0 28 28" fill="none">
        <circle cx="14" cy="14" r="14" fill="white"/>
        <path d="M8 14.5l3.5 3.5 9-9" stroke="#1E1E1E" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
      </svg>
      <span class="sidebar__logo-text">trendsee</span>
      <span class="sidebar__logo-badge">Beta</span>
    </div>

    <div class="sidebar__section">
      <p class="sidebar__label">Поиск контента</p>
      <nav class="sidebar__nav">
        <a v-for="item in searchItems" :key="item.label"
          :class="['sidebar__link', { 'sidebar__link--active': item.active }]"
          href="#" @click.prevent>
          <span class="sidebar__icon" v-html="item.icon"></span>
          <span>{{ item.label }}</span>
          <span v-if="item.badge" class="sidebar__badge">{{ item.badge }}</span>
        </a>
      </nav>
    </div>

    <div class="sidebar__section">
      <p class="sidebar__label">Работа с соцсетями</p>
      <nav class="sidebar__nav">
        <a v-for="item in socialItems" :key="item.label" class="sidebar__link" href="#" @click.prevent>
          <span class="sidebar__icon" v-html="item.icon"></span>
          <span>{{ item.label }}</span>
        </a>
      </nav>
    </div>

    <div class="sidebar__section">
      <p class="sidebar__label">Инструменты</p>
      <nav class="sidebar__nav">
        <a v-for="item in toolItems" :key="item.label" class="sidebar__link" href="#" @click.prevent>
          <span class="sidebar__icon" v-html="item.icon"></span>
          <span>{{ item.label }}</span>
          <span v-if="item.soon" class="sidebar__soon">Скоро</span>
        </a>
      </nav>
    </div>

    <div class="sidebar__spacer"></div>

    <div class="sidebar__tokens">
      <div class="sidebar__tokens-row">
        <span>🔥</span>
        <span class="sidebar__tokens-title">Токены</span>
        <span class="sidebar__tokens-count">1 245 / 4 497</span>
      </div>
      <div class="sidebar__tokens-bar"><div class="sidebar__tokens-fill" style="width:28%"></div></div>
    </div>

    <div class="sidebar__bottom">
      <span class="sidebar__creative">Creative +</span>
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="rgba(255,255,255,0.4)" stroke-width="2"><polyline points="9 18 15 12 9 6"/></svg>
    </div>

    <div class="sidebar__user">
      <div class="sidebar__user-avatar">{{ userName.charAt(0) }}</div>
      <div class="sidebar__user-info">
        <p class="sidebar__user-name">{{ userName }}</p>
        <p class="sidebar__user-sub">ID: {{ userId }}</p>
      </div>
      <button class="sidebar__logout" @click="$emit('logout')">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 21H5a2 2 0 01-2-2V5a2 2 0 012-2h4M16 17l5-5-5-5M21 12H9"/></svg>
      </button>
    </div>
  </aside>
</template>

<script setup>
defineProps({
  userName: { type: String, default: 'Гость' },
  userId: { type: Number, default: 0 },
})
defineEmits(['logout'])

const searchItems = [
  { label: 'Главная', active: true, icon: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 9l9-7 9 7v11a2 2 0 01-2 2H5a2 2 0 01-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>' },
  { label: 'Видео', icon: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/></svg>' },
  { label: 'Шпионаж', icon: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="3"/><path d="M20 12c-1.5 4-4.5 7-8 7s-6.5-3-8-7c1.5-4 4.5-7 8-7s6.5 3 8 7z"/></svg>' },
  { label: 'Контент радар', badge: '712', icon: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="3"/></svg>' },
]
const socialItems = [
  { label: 'Кросс-постинг', icon: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M17 1l4 4-4 4"/><path d="M3 11V9a4 4 0 014-4h14M7 23l-4-4 4-4"/><path d="M21 13v2a4 4 0 01-4 4H3"/></svg>' },
  { label: 'Чат боты', icon: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="18" height="14" rx="2"/><path d="M8 21h8l-4-4"/></svg>' },
]
const toolItems = [
  { label: 'ИИ-сценарий', icon: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"/></svg>' },
  { label: 'Карусели', icon: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="2" y="3" width="20" height="18" rx="2"/></svg>' },
  { label: 'Анализ видео', icon: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M14.7 6.3a1 1 0 000 1.4l1.6 1.6a1 1 0 001.4 0l3.77-3.77a6 6 0 01-7.94 7.94l-6.91 6.91a2.12 2.12 0 01-3-3l6.91-6.91a6 6 0 017.94-7.94l-3.76 3.76z"/></svg>' },
  { label: 'Анализ профиля', icon: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M20 21v-2a4 4 0 00-4-4H8a4 4 0 00-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>' },
  { label: 'Черновик', soon: true, icon: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M11 4H4a2 2 0 00-2 2v14a2 2 0 002 2h14a2 2 0 002-2v-7"/><path d="M18.5 2.5a2.121 2.121 0 013 3L12 15l-4 1 1-4 9.5-9.5z"/></svg>' },
]
</script>

<style scoped>
.sidebar {
  position: fixed; left: 0; top: 0; bottom: 0;
  width: var(--sidebar-width);
  background: var(--color-sidebar);
  color: white;
  display: flex; flex-direction: column;
  padding: 20px 14px;
  overflow-y: auto;
  z-index: 100;
}

.sidebar__logo { display: flex; align-items: center; gap: 10px; padding: 0 8px 24px; }
.sidebar__logo-text { font-size: 20px; font-weight: 700; letter-spacing: -0.3px; }
.sidebar__logo-badge { font-size: 10px; font-weight: 600; background: rgba(255,255,255,0.12); padding: 2px 8px; border-radius: var(--radius-full); }

.sidebar__section { margin-bottom: 16px; }
.sidebar__label { font-size: 12px; font-weight: 500; color: rgba(255,255,255,0.35); padding: 0 10px; margin-bottom: 6px; }

.sidebar__nav { display: flex; flex-direction: column; gap: 1px; }
.sidebar__link {
  display: flex; align-items: center; gap: 12px;
  padding: 9px 12px; border-radius: var(--radius-sm);
  font-size: 14px; font-weight: 500;
  color: rgba(255,255,255,0.65);
  transition: all 0.12s ease;
}
.sidebar__link:hover { background: var(--color-sidebar-hover); color: white; }
.sidebar__link--active { background: var(--color-sidebar-active); color: white; }
.sidebar__icon { display: flex; align-items: center; opacity: 0.65; flex-shrink: 0; }
.sidebar__link--active .sidebar__icon, .sidebar__link:hover .sidebar__icon { opacity: 1; }

.sidebar__badge { margin-left: auto; font-size: 12px; font-weight: 600; background: var(--color-primary); color: white; padding: 1px 8px; border-radius: var(--radius-full); }
.sidebar__soon { margin-left: auto; font-size: 11px; color: rgba(255,255,255,0.3); border: 1px solid rgba(255,255,255,0.12); padding: 1px 8px; border-radius: var(--radius-full); }

.sidebar__spacer { flex: 1; }

.sidebar__tokens { padding: 14px 12px; background: rgba(255,255,255,0.05); border-radius: var(--radius-md); margin-bottom: 12px; }
.sidebar__tokens-row { display: flex; align-items: center; gap: 8px; margin-bottom: 8px; }
.sidebar__tokens-title { font-size: 13px; font-weight: 600; }
.sidebar__tokens-count { margin-left: auto; font-size: 13px; color: rgba(255,255,255,0.5); }
.sidebar__tokens-bar { height: 4px; background: rgba(255,255,255,0.1); border-radius: 2px; }
.sidebar__tokens-fill { height: 100%; background: var(--color-primary); border-radius: 2px; }

.sidebar__bottom { display: flex; align-items: center; justify-content: space-between; padding: 8px 12px; margin-bottom: 12px; }
.sidebar__creative { font-size: 13px; color: rgba(255,255,255,0.5); }

.sidebar__user { display: flex; align-items: center; gap: 10px; padding: 8px; }
.sidebar__user-avatar { width: 34px; height: 34px; border-radius: 50%; background: var(--color-primary); display: flex; align-items: center; justify-content: center; font-weight: 600; font-size: 14px; flex-shrink: 0; }
.sidebar__user-info { flex: 1; min-width: 0; }
.sidebar__user-name { font-size: 13px; font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.sidebar__user-sub { font-size: 11px; color: rgba(255,255,255,0.35); }
.sidebar__logout { color: rgba(255,255,255,0.35); padding: 4px; }
.sidebar__logout:hover { color: white; }

@media (max-width: 768px) { .sidebar { display: none; } }
</style>
