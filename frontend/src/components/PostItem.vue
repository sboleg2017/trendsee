<template>
  <article class="card" @click="$emit('select', post)">
    <!-- Thumbnail area -->
    <div class="card__thumb" :style="{ background: cardGradient }">
      <!-- Top left badges -->
      <div class="card__badges-left">
        <span class="card__badge">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="white"><rect x="2" y="4" width="20" height="16" rx="2" fill="none" stroke="white" stroke-width="2"/><path d="M10 9l5 3-5 3V9z" fill="white"/></svg>
          Reels
        </span>
        <span class="card__badge">
          <span class="card__badge-fire">🔥</span> X10
        </span>
      </div>

      <!-- Top right actions -->
      <div class="card__actions-right">
        <button class="card__action" @click.stop>
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.8"><path d="M20.84 4.61a5.5 5.5 0 00-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 00-7.78 7.78L12 21.23l8.84-8.84a5.5 5.5 0 000-7.78z"/></svg>
        </button>
        <button class="card__action" @click.stop>
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.8"><path d="M18 13v6a2 2 0 01-2 2H5a2 2 0 01-2-2V8a2 2 0 012-2h6"/><polyline points="15,3 21,3 21,9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>
        </button>
      </div>

      <!-- Center title -->
      <div class="card__center">
        <h3 class="card__title">{{ post.title }}</h3>
      </div>

      <!-- Stats bar bottom -->
      <div class="card__stats">
        <div class="card__stat">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.8"><circle cx="12" cy="12" r="3"/><path d="M20 12c-1.5 4-4.5 7-8 7s-6.5-3-8-7c1.5-4 4.5-7 8-7s6.5 3 8 7z"/></svg>
          <span>105k</span>
        </div>
        <div class="card__stat">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.8"><path d="M20.84 4.61a5.5 5.5 0 00-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 00-7.78 7.78L12 21.23l8.84-8.84a5.5 5.5 0 000-7.78z"/></svg>
          <span>85k</span>
        </div>
        <div class="card__stat">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.8"><path d="M21 15a2 2 0 01-2 2H7l-4 4V5a2 2 0 012-2h14a2 2 0 012 2z"/></svg>
          <span>15k</span>
        </div>
        <div class="card__stat">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.8"><path d="M17 1l4 4-4 4"/><path d="M3 11V9a4 4 0 014-4h14M7 23l-4-4 4-4"/><path d="M21 13v2a4 4 0 01-4 4H3"/></svg>
          <span>485</span>
        </div>
      </div>
    </div>

    <!-- Author row -->
    <div class="card__author">
      <div class="card__avatar">{{ post.user_id }}</div>
      <div class="card__author-info">
        <span class="card__author-name">@blogerich</span>
        <span class="card__author-subs">384.5K</span>
      </div>
      <button class="card__follow" @click.stop>
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#6B7280" stroke-width="2"><path d="M16 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2"/><circle cx="8.5" cy="7" r="4"/><line x1="20" y1="8" x2="20" y2="14"/><line x1="23" y1="11" x2="17" y2="11"/></svg>
      </button>
    </div>

    <!-- Description -->
    <p class="card__desc">{{ truncatedText }}</p>

    <!-- Date -->
    <time class="card__date">{{ formattedDate }}</time>

    <!-- Analyze button -->
    <button class="card__analyze" @click.stop="$emit('select', post)">Анализ</button>
  </article>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  post: { type: Object, required: true },
})

defineEmits(['select'])

const gradients = [
  'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
  'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)',
  'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)',
  'linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)',
  'linear-gradient(135deg, #fa709a 0%, #fee140 100%)',
  'linear-gradient(135deg, #a18cd1 0%, #fbc2eb 100%)',
  'linear-gradient(135deg, #fccb90 0%, #d57eeb 100%)',
  'linear-gradient(135deg, #e0c3fc 0%, #8ec5fc 100%)',
]

const cardGradient = computed(() => gradients[props.post.id % gradients.length])

const truncatedText = computed(() => {
  const t = props.post.text || ''
  return t.length > 90 ? t.slice(0, 90) + '...' : t
})

const formattedDate = computed(() => {
  const d = new Date(props.post.created_at)
  return d.toLocaleDateString('ru-RU', { day: '2-digit', month: '2-digit', year: 'numeric' })
})
</script>

<style scoped>
.card {
  display: flex;
  flex-direction: column;
  cursor: pointer;
  transition: transform 0.2s ease;
}
.card:hover { transform: translateY(-3px); }

/* ─── Thumbnail ────────────── */
.card__thumb {
  position: relative;
  border-radius: var(--radius-lg);
  aspect-ratio: 3 / 4;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: var(--space-150);
}

.card__badges-left {
  display: flex;
  flex-direction: column;
  gap: 6px;
  align-items: flex-start;
}
.card__badge {
  display: inline-flex;
  align-items: center;
  gap: var(--space-50);
  background: var(--color-badge-bg);
  backdrop-filter: blur(8px);
  color: white;
  font-size: 12px;
  font-weight: 500;
  padding: var(--space-50) var(--space-100);
  border-radius: var(--radius-sm);
  letter-spacing: 0.4px;
}
.card__badge-fire { font-size: 14px; }

.card__actions-right {
  position: absolute;
  top: var(--space-150);
  right: var(--space-150);
  display: flex;
  flex-direction: column;
  gap: var(--space-100);
}
.card__action {
  width: 36px;
  height: 36px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--color-badge-bg);
  backdrop-filter: blur(8px);
  border-radius: var(--radius-md);
  transition: background 0.15s;
}
.card__action:hover { background: rgba(0,0,0,0.6); }

.card__center {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 0 8px;
}
.card__title {
  color: white;
  font-size: 15px;
  font-weight: 600;
  text-align: center;
  text-shadow: 0 1px 6px rgba(0,0,0,0.4);
  line-height: 1.35;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.card__stats {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: rgba(0,0,0,0.3);
  backdrop-filter: blur(4px);
  border-radius: var(--radius-md);
  padding: var(--space-100) var(--space-50);
}
.card__stat {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 3px;
  flex: 1;
}
.card__stat span {
  color: white;
  font-size: 12px;
  font-weight: 500;
  letter-spacing: 0.4px;
}

/* ─── Author ───────────────── */
.card__author {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-top: 12px;
}
.card__avatar {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: var(--color-primary);
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
  font-weight: 600;
  flex-shrink: 0;
}
.card__author-info { flex: 1; min-width: 0; }
.card__author-name {
  display: block;
  font-size: 14px;
  font-weight: 600;
  color: var(--color-text);
}
.card__author-subs {
  font-size: 12px;
  color: var(--color-text-muted);
}
.card__follow {
  width: 32px;
  height: 32px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: var(--radius-sm);
}
.card__follow:hover { background: #F3F4F6; }

/* ─── Text ─────────────────── */
.card__desc {
  font-size: 13px;
  color: var(--color-text);
  line-height: 1.4;
  margin-top: 8px;
}
.card__date {
  font-size: 12px;
  color: var(--color-text-muted);
  margin-top: 6px;
}

/* ─── Analyze button ───────── */
.card__analyze {
  margin-top: 12px;
  width: 100%;
  padding: 12px;
  background: var(--color-primary);
  color: white;
  font-size: 14px;
  font-weight: 600;
  border-radius: var(--radius-md);
  transition: background 0.15s;
}
.card__analyze:hover { background: var(--color-primary-hover); }
</style>
