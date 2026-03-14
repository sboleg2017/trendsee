<template>
  <Transition name="modal-fade">
    <div v-if="post" class="overlay" @click.self="$emit('close')">
      <Transition name="slide-right">
        <div v-if="post" class="analysis">
          <!-- Close button -->
          <button class="analysis__close" @click="$emit('close')">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 6L6 18M6 6l12 12"/></svg>
          </button>

          <div class="analysis__layout">
            <!-- ═══ LEFT — Video preview + stats ═══ -->
            <div class="analysis__left">
              <div class="analysis__video" :style="{ background: cardGradient }">
                <!-- Play button -->
                <div class="analysis__play">
                  <svg width="32" height="32" viewBox="0 0 24 24" fill="white"><path d="M8 5v14l11-7z"/></svg>
                </div>
              </div>

              <!-- Author -->
              <div class="analysis__author">
                <div class="analysis__avatar">{{ post.user_id }}</div>
                <div>
                  <p class="analysis__author-name">@blogerich</p>
                  <p class="analysis__author-subs">384.5K</p>
                </div>
              </div>

              <!-- Description -->
              <p class="analysis__desc">{{ post.text }}</p>
              <button class="analysis__more-text">Ещё</button>

              <!-- Stats list -->
              <div class="analysis__stats-list">
                <div class="analysis__stats-row">
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#6B7280" stroke-width="1.8"><circle cx="12" cy="12" r="3"/><path d="M20 12c-1.5 4-4.5 7-8 7s-6.5-3-8-7c1.5-4 4.5-7 8-7s6.5 3 8 7z"/></svg>
                  <span class="analysis__stats-label">Просмотры</span>
                  <span class="analysis__stats-val">1,2 млн</span>
                </div>
                <div class="analysis__stats-row">
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#EF4444" stroke-width="1.8"><path d="M20.84 4.61a5.5 5.5 0 00-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 00-7.78 7.78L12 21.23l8.84-8.84a5.5 5.5 0 000-7.78z"/></svg>
                  <span class="analysis__stats-label">Лайки</span>
                  <span class="analysis__stats-val">1,2 млн</span>
                </div>
                <div class="analysis__stats-row">
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#3B82F6" stroke-width="1.8"><path d="M21 15a2 2 0 01-2 2H7l-4 4V5a2 2 0 012-2h14a2 2 0 012 2z"/></svg>
                  <span class="analysis__stats-label">Комментарии</span>
                  <span class="analysis__stats-val">1,2 млн</span>
                </div>
                <div class="analysis__stats-row">
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#8B5CF6" stroke-width="1.8"><path d="M17 1l4 4-4 4"/><path d="M3 11V9a4 4 0 014-4h14M7 23l-4-4 4-4"/><path d="M21 13v2a4 4 0 01-4 4H3"/></svg>
                  <span class="analysis__stats-label">Репосты</span>
                  <span class="analysis__stats-val">1,2 млн</span>
                </div>
                <div class="analysis__stats-row">
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#F59E0B" stroke-width="1.8"><circle cx="12" cy="12" r="10"/><path d="M12 8v8M8 12h8"/></svg>
                  <span class="analysis__stats-label">ER</span>
                  <span class="analysis__stats-val">1,2 млн</span>
                </div>
              </div>
            </div>

            <!-- ═══ RIGHT — Analysis content ═══ -->
            <div class="analysis__right">
              <p class="analysis__topic">Тема видео</p>
              <h2 class="analysis__title">{{ post.title }}</h2>

              <!-- Tags -->
              <div class="analysis__tags">
                <span class="tag tag--yellow">Туториал</span>
                <span class="tag tag--green">Энергичное видео</span>
                <span class="tag tag--orange">Изи монтаж</span>
                <span class="tag tag--blue">Трендовый звук</span>
                <span class="tag tag--purple">Лид магнит</span>
                <span class="tag tag--pink">Красота и здоровье</span>
              </div>

              <!-- Транскрибация -->
              <div class="analysis__section">
                <div class="analysis__section-header">
                  <h3>Транскрибация</h3>
                  <button class="analysis__translate-btn">🔄 Переведено</button>
                </div>
                <div class="analysis__transcript">
                  <p>{{ post.text }}</p>
                </div>
              </div>

              <!-- Адаптировать -->
              <button class="analysis__adapt-btn">✨ Адаптировать</button>

              <!-- Суть -->
              <div class="analysis__section">
                <h3>Суть</h3>
                <div class="analysis__content-block">
                  <p>Разбор состава/логики: он в человеческих словах переводит состав/механику
                  ("что реально делает Х"), называет 2-3 работающих активных компонента и 2-3
                  маркетинговых "пустых" обещания.</p>
                </div>
              </div>

              <!-- Структура -->
              <div class="analysis__section">
                <h3>Структура</h3>
                <div class="analysis__timeline">
                  <div class="analysis__timeline-item">
                    <span class="analysis__timeline-time">0-3 сек.</span>
                    <div class="analysis__timeline-dot analysis__timeline-dot--red"></div>
                    <div>
                      <p class="analysis__timeline-title">Шок-сравнение</p>
                      <p class="analysis__timeline-desc">Визуальный (Девушка с предметом) + Текст на экране: "Это спасет вашу зиму"</p>
                    </div>
                  </div>
                  <div class="analysis__timeline-item">
                    <span class="analysis__timeline-time">3-15 сек.</span>
                    <div class="analysis__timeline-dot analysis__timeline-dot--orange"></div>
                    <div>
                      <p class="analysis__timeline-title">Сюжет</p>
                      <p class="analysis__timeline-desc">[Герой] показывает проблему → Резкая смена кадра → Решение</p>
                    </div>
                  </div>
                  <div class="analysis__timeline-item">
                    <span class="analysis__timeline-time">15-120 сек.</span>
                    <div class="analysis__timeline-dot analysis__timeline-dot--purple"></div>
                    <div>
                      <p class="analysis__timeline-title">Финал / CTA</p>
                      <p class="analysis__timeline-desc">Призыв: "Пиши слово 'ССЫЛКА' в комменты"</p>
                    </div>
                  </div>
                </div>
              </div>

              <!-- Хуки -->
              <div class="analysis__section">
                <div class="analysis__hook-item">
                  <div class="analysis__hook-header">
                    <h4>Хук фраза</h4>
                    <button class="analysis__copy-btn">
                      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#9CA3AF" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg>
                    </button>
                  </div>
                  <p class="analysis__hook-text">Одна из них — пустышка. Угадаешь какая?</p>
                </div>
                <div class="analysis__hook-item">
                  <div class="analysis__hook-header">
                    <h4>Визуальный хук</h4>
                    <button class="analysis__copy-btn">
                      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#9CA3AF" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg>
                    </button>
                  </div>
                  <p class="analysis__hook-text">Одна из них — пустышка. Угадаешь какая?</p>
                </div>
                <div class="analysis__hook-item">
                  <div class="analysis__hook-header">
                    <h4>Текстовый хук</h4>
                    <button class="analysis__copy-btn">
                      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#9CA3AF" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg>
                    </button>
                  </div>
                  <p class="analysis__hook-text">Одна из них — пустышка. Угадаешь какая?</p>
                </div>
              </div>

              <!-- Рабочие приёмы -->
              <div class="analysis__section">
                <h3>Рабочие приемы</h3>

                <div class="analysis__technique">
                  <h4>2. Суть видео</h4>
                  <p><strong>Приём:</strong> "Кому подходит / кому нет" двумя блоками.</p>
                  <p class="analysis__why"><strong>Почему сработало:</strong> это формат "диагноз + лечение = решение". Люди сохраняют не эмоции, а инструкцию. И это "обзор", а не философия.</p>
                </div>

                <div class="analysis__technique">
                  <h4>3. Монтаж</h4>
                  <p><strong>Приём:</strong> смена плана каждые 1-2 секунды: лицо → продукт крупно → рука (демо) → снова лицо.</p>
                  <p class="analysis__why"><strong>Почему сработало:</strong> вертикалки смотрят на автопилоте. Частая смена планов держит внимание даже без звука.</p>
                </div>
              </div>

              <!-- Воронка / Маркетинг -->
              <div class="analysis__section">
                <h3>Воронка / Маркетинг</h3>

                <div class="analysis__funnel-item">
                  <h4>CTA голос/визуал</h4>
                  <p class="analysis__why">Почему сработало: зритель узнаёт свой бар мгновенно. Это не "мнение", а физический факт в кадре, мозг цепляется.</p>
                </div>
                <div class="analysis__funnel-item">
                  <h4>Триггер</h4>
                  <p class="analysis__why">Почему сработало: зритель узнаёт свой бар мгновенно. Это не "мнение", а физический факт в кадре, мозг цепляется.</p>
                </div>
                <div class="analysis__funnel-item">
                  <h4>Куда ведет</h4>
                  <p class="analysis__why">Почему сработало: зритель узнаёт свой бар мгновенно. Это не "мнение", а физический факт в кадре, мозг цепляется.</p>
                </div>
                <div class="analysis__funnel-item">
                  <h4>Лид-магнит</h4>
                  <p class="analysis__why">Почему сработало: зритель узнаёт свой бар мгновенно. Это не "мнение", а физический факт в кадре, мозг цепляется.</p>
                </div>
              </div>

              <!-- Meta (for API data) -->
              <div class="analysis__meta">
                <span class="analysis__meta-badge" :class="post.source === 'redis' ? 'analysis__meta-badge--hot' : ''">
                  {{ post.source === 'redis' ? '⚡ Redis (горячий)' : '🐘 PostgreSQL' }}
                </span>
                <span class="analysis__meta-info">ID: {{ post.id }} · User: {{ post.user_id }} · {{ formatDate(post.created_at) }}</span>
              </div>
            </div>
          </div>
        </div>
      </Transition>
    </div>
  </Transition>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  post: { type: Object, default: null },
})
defineEmits(['close'])

const gradients = [
  'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
  'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)',
  'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)',
  'linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)',
  'linear-gradient(135deg, #fa709a 0%, #fee140 100%)',
  'linear-gradient(135deg, #a18cd1 0%, #fbc2eb 100%)',
]
const cardGradient = computed(() => props.post ? gradients[props.post.id % gradients.length] : gradients[0])

function formatDate(d) {
  return new Date(d).toLocaleString('ru-RU', { day:'2-digit', month:'2-digit', year:'numeric', hour:'2-digit', minute:'2-digit' })
}
</script>

<style scoped>
.overlay {
  position: fixed;
  inset: 0;
  background: var(--color-overlay);
  z-index: 1000;
  display: flex;
  justify-content: flex-end;
}

.analysis {
  width: 820px;
  max-width: 100%;
  height: 100vh;
  background: var(--color-surface);
  overflow-y: auto;
  position: relative;
  box-shadow: -8px 0 30px rgba(0,0,0,0.15);
}

.analysis__close {
  position: absolute;
  top: 16px;
  right: 16px;
  z-index: 10;
  width: 32px;
  height: 32px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: var(--radius-sm);
  color: var(--color-text-muted);
  background: var(--color-surface);
}
.analysis__close:hover { background: #F3F4F6; color: var(--color-text); }

.analysis__layout {
  display: grid;
  grid-template-columns: 240px 1fr;
  gap: 28px;
  padding: 28px;
}

/* ─── LEFT ─────────────────── */
.analysis__left {
  display: flex;
  flex-direction: column;
}

.analysis__video {
  border-radius: var(--radius-lg);
  aspect-ratio: 9 / 16;
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  overflow: hidden;
}

.analysis__play {
  width: 56px;
  height: 56px;
  background: rgba(0,0,0,0.4);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  backdrop-filter: blur(4px);
}

.analysis__author {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-top: 16px;
}
.analysis__avatar {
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
.analysis__author-name { font-size: 14px; font-weight: 600; }
.analysis__author-subs { font-size: 12px; color: var(--color-text-muted); }

.analysis__desc {
  font-size: 13px;
  color: var(--color-text-secondary);
  line-height: 1.5;
  margin-top: 12px;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.analysis__more-text {
  font-size: 13px;
  color: var(--color-text-muted);
  text-align: left;
  margin-top: 2px;
}

.analysis__stats-list {
  margin-top: 16px;
  display: flex;
  flex-direction: column;
  gap: 2px;
}
.analysis__stats-row {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 12px;
  border-radius: var(--radius-sm);
}
.analysis__stats-row:hover { background: #F9FAFB; }
.analysis__stats-label {
  flex: 1;
  font-size: 13px;
  color: var(--color-text-secondary);
}
.analysis__stats-val {
  font-size: 13px;
  font-weight: 600;
  color: var(--color-text);
}

/* ─── RIGHT ────────────────── */
.analysis__right {
  display: flex;
  flex-direction: column;
}

.analysis__topic {
  font-size: 12px;
  color: var(--color-text-muted);
  margin-bottom: 4px;
}
.analysis__title {
  font-size: 22px;
  font-weight: 700;
  line-height: 1.3;
  margin-bottom: 16px;
}

.analysis__tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 24px;
}
.tag {
  font-size: 12px;
  font-weight: 500;
  padding: 4px 12px;
  border-radius: var(--radius-full);
}
.tag--yellow { background: var(--color-tag-yellow-bg); color: var(--color-tag-yellow-text); }
.tag--green { background: var(--color-tag-green-bg); color: var(--color-tag-green-text); }
.tag--orange { background: var(--color-tag-orange-bg); color: var(--color-tag-orange-text); }
.tag--blue { background: var(--color-tag-blue-bg); color: var(--color-tag-blue-text); }
.tag--purple { background: var(--color-tag-purple-bg); color: var(--color-tag-purple-text); }
.tag--pink { background: var(--color-tag-pink-bg); color: var(--color-tag-pink-text); }

/* ─── Sections ─────────────── */
.analysis__section {
  margin-bottom: 24px;
}
.analysis__section h3 {
  font-size: 15px;
  font-weight: 700;
  margin-bottom: 12px;
  color: var(--color-text);
}
.analysis__section-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 12px;
}
.analysis__translate-btn {
  font-size: 12px;
  color: var(--color-primary);
  font-weight: 500;
  padding: 4px 10px;
  border-radius: var(--radius-full);
  border: 1px solid var(--color-border);
}
.analysis__transcript {
  background: #F9FAFB;
  border-radius: var(--radius-md);
  padding: 16px;
}
.analysis__transcript p {
  font-size: 14px;
  line-height: 1.7;
  color: var(--color-text-secondary);
}
.analysis__content-block {
  background: #F9FAFB;
  border-radius: var(--radius-md);
  padding: 16px;
  font-size: 14px;
  line-height: 1.7;
  color: var(--color-text-secondary);
}

.analysis__adapt-btn {
  width: 100%;
  padding: 14px;
  background: var(--color-primary);
  color: white;
  font-size: 15px;
  font-weight: 600;
  border-radius: var(--radius-md);
  margin-bottom: 24px;
  transition: background 0.15s;
}
.analysis__adapt-btn:hover { background: var(--color-primary-hover); }

/* ─── Timeline ─────────────── */
.analysis__timeline {
  display: flex;
  flex-direction: column;
  gap: 0;
  padding-left: 4px;
}
.analysis__timeline-item {
  display: flex;
  gap: 12px;
  padding: 12px 0;
  border-left: 2px solid var(--color-border);
  margin-left: 60px;
  padding-left: 16px;
  position: relative;
}
.analysis__timeline-time {
  position: absolute;
  left: -76px;
  top: 12px;
  font-size: 12px;
  color: var(--color-text-muted);
  width: 60px;
  text-align: right;
}
.analysis__timeline-dot {
  width: 12px;
  height: 12px;
  border-radius: 50%;
  flex-shrink: 0;
  margin-top: 3px;
  position: absolute;
  left: -7px;
}
.analysis__timeline-dot--red { background: #EF4444; }
.analysis__timeline-dot--orange { background: #F59E0B; }
.analysis__timeline-dot--purple { background: #8B5CF6; }
.analysis__timeline-title { font-size: 14px; font-weight: 600; margin-bottom: 4px; }
.analysis__timeline-desc { font-size: 13px; color: var(--color-text-secondary); line-height: 1.5; }

/* ─── Hooks ────────────────── */
.analysis__hook-item {
  padding: 14px 16px;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  margin-bottom: 8px;
}
.analysis__hook-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 6px;
}
.analysis__hook-header h4 { font-size: 14px; font-weight: 600; }
.analysis__copy-btn { padding: 4px; border-radius: 4px; }
.analysis__copy-btn:hover { background: #F3F4F6; }
.analysis__hook-text { font-size: 13px; color: var(--color-text-secondary); }

/* ─── Techniques ───────────── */
.analysis__technique {
  background: #F9FAFB;
  border-radius: var(--radius-md);
  padding: 16px;
  margin-bottom: 10px;
}
.analysis__technique h4 { font-size: 14px; font-weight: 600; margin-bottom: 8px; }
.analysis__technique p { font-size: 13px; line-height: 1.6; color: var(--color-text-secondary); margin-bottom: 6px; }
.analysis__why { font-size: 13px; line-height: 1.6; color: var(--color-text-muted); }

/* ─── Funnel ───────────────── */
.analysis__funnel-item {
  padding: 14px 0;
  border-bottom: 1px solid var(--color-border);
}
.analysis__funnel-item:last-child { border-bottom: none; }
.analysis__funnel-item h4 { font-size: 14px; font-weight: 600; margin-bottom: 6px; }

/* ─── Meta ─────────────────── */
.analysis__meta {
  display: flex;
  align-items: center;
  gap: 12px;
  padding-top: 20px;
  border-top: 1px solid var(--color-border);
  margin-top: 8px;
}
.analysis__meta-badge {
  font-size: 11px;
  font-weight: 600;
  padding: 3px 10px;
  border-radius: var(--radius-full);
  background: #F3F4F6;
  color: var(--color-text-secondary);
}
.analysis__meta-badge--hot { background: #FEF3C7; color: #D97706; }
.analysis__meta-info { font-size: 12px; color: var(--color-text-muted); }

@media (max-width: 768px) {
  .analysis { width: 100%; }
  .analysis__layout {
    grid-template-columns: 1fr;
    gap: 20px;
    padding: 20px;
  }
  .analysis__video { aspect-ratio: 1; }
}
</style>
