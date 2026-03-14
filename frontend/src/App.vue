<template>
  <div class="app-layout">
    <AppSidebar
      :user-name="currentUserName"
      :user-id="currentUserId"
      @logout="handleLogout"
    />
    <main class="app-main">
      <FeedView />
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import AppSidebar from './components/AppSidebar.vue'
import FeedView from './views/FeedView.vue'
import { clearToken } from './api'

const currentUserName = ref(localStorage.getItem('trendsee_user_name') || 'Гость')
const currentUserId = ref(Number(localStorage.getItem('trendsee_user_id')) || 0)

function handleLogout() {
  clearToken()
  localStorage.removeItem('trendsee_user_id')
  localStorage.removeItem('trendsee_user_name')
  window.location.reload()
}

onMounted(() => {
  // Обновляем имя при изменении в localStorage
  window.addEventListener('storage', () => {
    currentUserName.value = localStorage.getItem('trendsee_user_name') || 'Гость'
    currentUserId.value = Number(localStorage.getItem('trendsee_user_id')) || 0
  })
})
</script>

<style scoped>
.app-layout {
  display: flex;
  min-height: 100vh;
}

.app-main {
  flex: 1;
  margin-left: var(--sidebar-width);
  min-height: 100vh;
}

@media (max-width: 768px) {
  .app-main {
    margin-left: 0;
  }
}
</style>
