<template>
  <div class="feed">
    <div v-if="!isAuthed" class="feed__auth">
      <div class="feed__auth-card">
        <h2>Добро пожаловать в Trendsee</h2>
        <p>Введите имя для начала работы</p>
        <div class="feed__auth-form">
          <input v-model="userName" class="feed__input" placeholder="Ваше имя" @keyup.enter="handleAuth" />
          <button class="feed__auth-btn" @click="handleAuth" :disabled="!userName.trim() || isAuthLoading">
            {{ isAuthLoading ? '...' : 'Войти' }}
          </button>
        </div>
        <p v-if="authError" class="feed__error">{{ authError }}</p>
      </div>
    </div>

    <template v-else>
      <div class="feed__header">
        <div>
          <h1 class="feed__title">Результаты поиска</h1>
          <p class="feed__subtitle">Видео: {{ posts.length }} из {{ totalPosts }}</p>
        </div>
        <button class="feed__add-btn" @click="showCreateForm = !showCreateForm">+ Новая публикация</button>
      </div>

      <Transition name="modal-slide">
        <div v-if="showCreateForm" class="feed__create">
          <input v-model="newTitle" class="feed__input" placeholder="Заголовок публикации" />
          <textarea v-model="newText" class="feed__textarea" placeholder="Текст публикации..." rows="3"></textarea>
          <div class="feed__create-actions">
            <button class="feed__create-btn" @click="handleCreate" :disabled="!newTitle.trim() || !newText.trim()">Опубликовать</button>
            <button class="feed__cancel-btn" @click="showCreateForm = false">Отмена</button>
          </div>
        </div>
      </Transition>

      <div class="feed__grid">
        <PostItem v-for="post in posts" :key="post.id" :post="post" @select="selectedPost = $event" />
      </div>

      <LoadingSpinner v-if="isLoading" text="Загрузка публикаций..." />

      <p v-if="!hasMore && posts.length > 0" class="feed__end">Все публикации загружены</p>

      <div v-if="!isLoading && posts.length === 0" class="feed__empty">
        <p>Публикаций пока нет</p>
        <button class="feed__auth-btn" @click="showCreateForm = true">Создать первую</button>
      </div>

      <div v-if="hasMore && !isLoading && posts.length > 0" class="feed__more">
        <button class="feed__more-btn" @click="loadNextPage">⚡ Найти ещё ролики</button>
      </div>

      <!-- Bottom counter like Figma -->
      <div v-if="posts.length > 0" class="feed__counter">
        Видео: {{ posts.length }} из {{ totalPosts }}
      </div>
    </template>

    <PostModal :post="selectedPost" @close="selectedPost = null" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { createUser, getPublications, createPublication, getTokenById } from '../api'
import { useInfiniteScroll } from '../composables/useInfiniteScroll'
import PostItem from '../components/PostItem.vue'
import PostModal from '../components/PostModal.vue'
import LoadingSpinner from '../components/LoadingSpinner.vue'

const posts = ref([])
const selectedPost = ref(null)
const page = ref(1)
const perPage = 12
const totalPosts = ref(0)

const userName = ref('')
const userId = ref(null)
const authError = ref('')
const isAuthLoading = ref(false)
const isAuthed = ref(!!localStorage.getItem('trendsee_token'))

const showCreateForm = ref(false)
const newTitle = ref('')
const newText = ref('')

async function handleAuth() {
  if (!userName.value.trim()) return
  isAuthLoading.value = true
  authError.value = ''
  try {
    const data = await createUser(userName.value.trim())
    userId.value = data.user.id
    localStorage.setItem('trendsee_user_id', data.user.id)
    localStorage.setItem('trendsee_user_name', data.user.name)
    isAuthed.value = true
    await loadInitial()
  } catch {
    authError.value = 'Ошибка при создании пользователя.'
  } finally {
    isAuthLoading.value = false
  }
}

async function loadInitial() {
  const uid = localStorage.getItem('trendsee_user_id')
  if (!uid) return
  userId.value = Number(uid)
  page.value = 1
  posts.value = []
  try {
    const data = await getPublications(userId.value, 1, perPage)
    posts.value = data.items
    totalPosts.value = data.total
    hasMore.value = data.has_more
    page.value = 2
  } catch {
    try {
      await getTokenById(userId.value)
      const data = await getPublications(userId.value, 1, perPage)
      posts.value = data.items
      totalPosts.value = data.total
      hasMore.value = data.has_more
      page.value = 2
    } catch {
      localStorage.removeItem('trendsee_token')
      localStorage.removeItem('trendsee_user_id')
      isAuthed.value = false
    }
  }
}

async function loadNextPage() {
  if (!userId.value) return false
  try {
    const data = await getPublications(userId.value, page.value, perPage)
    posts.value = [...posts.value, ...data.items]
    totalPosts.value = data.total
    page.value++
    return data.has_more
  } catch { return false }
}

async function handleCreate() {
  if (!newTitle.value.trim() || !newText.value.trim()) return
  try {
    const pub = await createPublication(newTitle.value.trim(), newText.value.trim())
    posts.value.unshift(pub)
    totalPosts.value++
    newTitle.value = ''
    newText.value = ''
    showCreateForm.value = false
  } catch (err) { console.error(err) }
}

const { isLoading, hasMore } = useInfiniteScroll(loadNextPage, 500)

onMounted(() => { if (isAuthed.value) loadInitial() })
</script>

<style scoped>
.feed { padding: 24px 28px; }

.feed__auth { display: flex; align-items: center; justify-content: center; min-height: 60vh; }
.feed__auth-card { background: var(--color-surface); border-radius: var(--radius-xl); padding: 40px; text-align: center; max-width: 400px; width: 100%; box-shadow: 0 4px 20px rgba(0,0,0,0.05); }
.feed__auth-card h2 { font-size: 22px; font-weight: 700; margin-bottom: 8px; }
.feed__auth-card p { font-size: 14px; color: var(--color-text-secondary); margin-bottom: 24px; }
.feed__auth-form { display: flex; gap: 10px; }
.feed__input { flex: 1; padding: 12px 16px; border: 1px solid var(--color-border); border-radius: var(--radius-md); font-size: 14px; font-family: inherit; outline: none; }
.feed__input:focus { border-color: var(--color-primary); }
.feed__auth-btn { padding: 12px 24px; background: var(--color-primary); color: white; font-size: 14px; font-weight: 600; border-radius: var(--radius-md); white-space: nowrap; }
.feed__auth-btn:hover { background: var(--color-primary-hover); }
.feed__auth-btn:disabled { opacity: 0.5; cursor: not-allowed; }
.feed__error { color: #EF4444; font-size: 13px; margin-top: 12px; }

.feed__header { display: flex; align-items: center; justify-content: space-between; margin-bottom: 20px; }
.feed__title { font-size: 20px; font-weight: 700; }
.feed__subtitle { font-size: 13px; color: var(--color-text-muted); margin-top: 2px; }
.feed__add-btn { padding: 10px 20px; background: var(--color-primary); color: white; font-size: 14px; font-weight: 600; border-radius: var(--radius-md); }
.feed__add-btn:hover { background: var(--color-primary-hover); }

.feed__create { background: var(--color-surface); border-radius: var(--radius-lg); padding: 20px; margin-bottom: 20px; display: flex; flex-direction: column; gap: 12px; box-shadow: 0 2px 12px rgba(0,0,0,0.05); }
.feed__textarea { padding: 12px 16px; border: 1px solid var(--color-border); border-radius: var(--radius-md); font-size: 14px; font-family: inherit; resize: vertical; outline: none; }
.feed__textarea:focus { border-color: var(--color-primary); }
.feed__create-actions { display: flex; gap: 10px; }
.feed__create-btn { padding: 10px 24px; background: var(--color-primary); color: white; font-weight: 600; border-radius: var(--radius-md); font-size: 14px; }
.feed__create-btn:disabled { opacity: 0.5; }
.feed__cancel-btn { padding: 10px 24px; background: #F3F4F6; color: var(--color-text-secondary); font-weight: 500; border-radius: var(--radius-md); font-size: 14px; }

.feed__grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px; }
.feed__end { text-align: center; padding: 32px 0; font-size: 14px; color: var(--color-text-muted); }
.feed__empty { text-align: center; padding: 60px 0; display: flex; flex-direction: column; align-items: center; gap: 16px; }
.feed__empty p { font-size: 16px; color: var(--color-text-muted); }

.feed__more { display: flex; justify-content: center; padding: 32px 0; }
.feed__more-btn { padding: 14px 32px; background: var(--color-primary); color: white; font-size: 15px; font-weight: 600; border-radius: var(--radius-full); box-shadow: 0 4px 20px rgba(79,70,229,0.35); transition: all 0.2s; }
.feed__more-btn:hover { transform: translateY(-2px); box-shadow: 0 6px 24px rgba(79,70,229,0.5); }

.feed__counter { position: fixed; bottom: 24px; right: 32px; background: var(--color-sidebar); color: white; font-size: 13px; font-weight: 500; padding: 10px 20px; border-radius: var(--radius-full); box-shadow: 0 4px 16px rgba(0,0,0,0.2); z-index: 50; }

@media (max-width: 1200px) { .feed__grid { grid-template-columns: repeat(3, 1fr); } }
@media (max-width: 900px) { .feed__grid { grid-template-columns: repeat(2, 1fr); } }
@media (max-width: 600px) { .feed { padding: 16px; } .feed__grid { grid-template-columns: 1fr; } }
</style>
