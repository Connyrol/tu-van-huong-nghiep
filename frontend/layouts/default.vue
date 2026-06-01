<template>
  <div class="min-h-screen bg-gray-50 text-gray-800">
    <header class="bg-white shadow-sm sticky top-0 z-50">
      <div class="max-w-7xl mx-auto px-4 flex justify-between h-16 items-center">
        <NuxtLink to="/" class="text-2xl font-bold text-blue-600">CareerGuide</NuxtLink>
        
        <!-- Menu -->
        <nav class="hidden md:flex space-x-6">
          <NuxtLink to="/consultants" class="text-gray-600 hover:text-blue-600">Cố vấn</NuxtLink>
          <NuxtLink to="/holland-test" class="text-gray-600 hover:text-blue-600">Trắc nghiệm</NuxtLink>
          <NuxtLink to="/resources/schools" class="text-gray-600 hover:text-blue-600">Trường học</NuxtLink>
        </nav>

        <!-- Phần hiển thị Avatar hoặc Nút Đăng nhập -->
        <div class="flex items-center space-x-4">
          <div v-if="isLoggedIn" class="flex items-center gap-4">
            <span class="text-sm font-medium">Chào, {{ userName }}</span>
            <div class="relative">
              <button @click="showMenu = !showMenu" class="w-10 h-10 rounded-full bg-blue-600 text-white font-bold flex items-center justify-center">
                {{ userInitials }}
              </button>
              <!-- Menu thả xuống -->
              <div v-if="showMenu" class="absolute right-0 mt-2 w-48 bg-white rounded-lg shadow-xl border py-2">
                <NuxtLink to="/profile" class="block px-4 py-2 hover:bg-gray-100">Hồ sơ của tôi</NuxtLink>
                <NuxtLink to="/appointments/my-appointments" class="block px-4 py-2 hover:bg-gray-100">Lịch của tôi</NuxtLink>
                <button @click="logout" class="block w-full text-left px-4 py-2 text-red-600 hover:bg-gray-100">Đăng xuất</button>
              </div>
            </div>
          </div>
          <div v-else>
            <NuxtLink to="/login" class="text-blue-600 font-medium">Đăng nhập</NuxtLink>
          </div>
        </div>
      </div>
    </header>

    <main class="max-w-7xl mx-auto px-4 py-8">
      <slot />
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'

const isLoggedIn = ref(false)
const showMenu = ref(false)
const userName = ref('')

onMounted(() => {
  const token = localStorage.getItem('access_token')
  const user = JSON.parse(localStorage.getItem('user_info') || '{}')
  if (token) {
    isLoggedIn.value = true
    userName.value = user.full_name || 'User'
  }
})

const userInitials = computed(() => userName.value.charAt(0).toUpperCase())

const logout = () => {
  localStorage.clear()
  isLoggedIn.value = false
  navigateTo('/login')
}
</script>