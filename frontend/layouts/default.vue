<template>
  <div class="min-h-screen bg-gray-50 text-gray-800">
    <header class="bg-white shadow-sm sticky top-0 z-50">
      <div class="max-w-7xl mx-auto px-4 flex justify-between h-16 items-center">
        <NuxtLink to="/" class="text-2xl font-bold text-blue-600 tracking-tight">CareerGuide</NuxtLink>
        
        <nav class="hidden md:flex space-x-8 items-center h-full">
          <NuxtLink to="/insights" class="text-gray-600 hover:text-blue-600 font-medium transition-colors">Góc nhìn hướng nghiệp</NuxtLink>
          
          <div class="relative group h-full flex items-center">
            <button class="text-gray-600 group-hover:text-blue-600 font-medium flex items-center gap-1 transition-colors focus:outline-none">
              Cố vấn
              <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4 transition-transform duration-200 group-hover:rotate-180" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
              </svg>
            </button>
            
            <div class="absolute top-[calc(100%-10px)] left-0 w-full h-[10px]"></div>

            <div class="absolute left-0 top-full mt-0 w-56 bg-white rounded-xl shadow-lg border border-gray-100 py-2 opacity-0 invisible group-hover:opacity-100 group-hover:visible transition-all duration-200 z-50 origin-top transform scale-95 group-hover:scale-100">
              <NuxtLink to="/consultants" class="block px-5 py-3 text-sm text-gray-700 hover:bg-blue-50 hover:text-blue-700 transition-colors font-medium border-b border-gray-50">
                Chuyên gia (1:1)
              </NuxtLink>
              <NuxtLink to="/chat" class="block px-5 py-3 text-sm text-gray-700 hover:bg-blue-50 hover:text-blue-700 transition-colors font-medium">
                Trợ lý AI
              </NuxtLink>
            </div>
          </div>

          <NuxtLink to="/holland-test" class="text-gray-600 hover:text-blue-600 font-medium transition-colors">Trắc nghiệm</NuxtLink>
          
          <div class="relative group h-full flex items-center">
            <button class="text-gray-600 group-hover:text-blue-600 font-medium flex items-center gap-1 transition-colors focus:outline-none">
              Tài Nguyên
              <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4 transition-transform duration-200 group-hover:rotate-180" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
              </svg>
            </button>
            
            <div class="absolute top-[calc(100%-10px)] left-0 w-full h-[10px]"></div>

            <div class="absolute left-0 top-full mt-0 w-56 bg-white rounded-xl shadow-lg border border-gray-100 py-2 opacity-0 invisible group-hover:opacity-100 group-hover:visible transition-all duration-200 z-50 origin-top transform scale-95 group-hover:scale-100">
              <NuxtLink to="/resources/majors" class="block px-5 py-3 text-sm text-gray-700 hover:bg-blue-50 hover:text-blue-700 transition-colors font-medium border-b border-gray-50">
                Ngành học
              </NuxtLink>
              <NuxtLink to="/resources/schools" class="block px-5 py-3 text-sm text-gray-700 hover:bg-blue-50 hover:text-blue-700 transition-colors font-medium border-b border-gray-50">
                Trường học
              </NuxtLink>
              <NuxtLink to="/resources/courses" class="block px-5 py-3 text-sm text-gray-700 hover:bg-blue-50 hover:text-blue-700 transition-colors font-medium">
                Khóa học
              </NuxtLink>
            </div>
          </div>
        </nav>

        <div class="flex items-center space-x-4">
          <div v-if="isLoggedIn" class="flex items-center gap-4">
            <span class="text-sm font-medium text-gray-600">Xin chào, {{ userName }}</span>
            <div class="relative">
              <button @click="showMenu = !showMenu" class="w-10 h-10 rounded-full bg-blue-600 text-white font-bold flex items-center justify-center hover:bg-blue-700 transition-colors shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2">
                {{ userInitials }}
              </button>
              
              <div v-if="showMenu" class="absolute right-0 mt-3 w-56 bg-white rounded-xl shadow-xl border border-gray-100 py-2 z-50">
                <div v-if="userRole === 'Consultant'" class="border-b border-gray-50 pb-1 mb-1">
                  <NuxtLink to="/consultant/appointments" @click="showMenu = false" class="block px-5 py-2.5 text-sm text-green-700 hover:bg-green-50 font-medium">📋 Quản lý lịch hẹn</NuxtLink>
                </div>
                <NuxtLink to="/profile" @click="showMenu = false" class="block px-5 py-2.5 text-sm text-gray-700 hover:bg-gray-50 hover:text-blue-600 font-medium">👤 Hồ sơ của tôi</NuxtLink>
                <NuxtLink to="/appointments/my-appointments" @click="showMenu = false" class="block px-5 py-2.5 text-sm text-gray-700 hover:bg-gray-50 hover:text-blue-600 font-medium">📅 Lịch của tôi</NuxtLink>
                <NuxtLink to="/mailbox" @click="showMenu = false" class="block px-5 py-2.5 text-sm text-gray-700 hover:bg-gray-50 hover:text-blue-600 font-medium">📬 Hòm thư nội bộ</NuxtLink>
                <div class="border-t border-gray-100 my-1"></div>
                <button @click="logout" class="block w-full text-left px-5 py-2.5 text-sm text-red-600 hover:bg-red-50 font-medium transition-colors">🚪 Đăng xuất</button>
              </div>
            </div>
          </div>
          <div v-else>
            <NuxtLink to="/login" class="bg-blue-600 text-white px-5 py-2.5 rounded-lg font-bold hover:bg-blue-700 transition-colors shadow-sm text-sm">
              Đăng nhập
            </NuxtLink>
          </div>
        </div>
      </div>
    </header>

    <main class="min-h-[calc(100vh-4rem)]">
      <slot />
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'

const isLoggedIn = ref(false)
const showMenu = ref(false)
const userName = ref('')
const userRole = ref('')

onMounted(() => {
  const token = localStorage.getItem('access_token')
  const user = JSON.parse(localStorage.getItem('user_info') || '{}')
  if (token) {
    isLoggedIn.value = true
    userName.value = user.full_name || 'User'
    userRole.value = user.role || ''
  }
})

const userInitials = computed(() => userName.value ? userName.value.charAt(0).toUpperCase() : 'U')

const logout = () => {
  localStorage.clear()
  isLoggedIn.value = false
  navigateTo('/login')
}
</script>