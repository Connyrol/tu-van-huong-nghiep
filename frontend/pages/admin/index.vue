<template>
  <div class="min-h-screen bg-gray-100 flex">
    
    <div class="w-64 bg-slate-900 text-white flex flex-col shrink-0">
      <div class="p-6 border-b border-slate-800">
        <h2 class="text-xl font-bold tracking-wider text-blue-400">ADMIN PORTAL</h2>
        <p class="text-xs text-slate-400 mt-1">Hệ thống CareerGuide</p>
      </div>
      
      <nav class="flex-1 p-4 space-y-2">
        <NuxtLink to="/admin" class="flex items-center gap-3 px-4 py-3 rounded-lg bg-blue-600 text-white font-medium">
          <span>📊</span> Tổng quan (Dashboard)
        </NuxtLink>
        <NuxtLink to="/admin/applications" class="flex items-center gap-3 px-4 py-3 rounded-lg text-slate-300 hover:bg-slate-800 hover:text-white transition-colors">
          <span>📄</span> Quản lý đơn đăng ký
        </NuxtLink>
        <NuxtLink to="/mailbox" class="flex items-center gap-3 px-4 py-3 rounded-lg text-slate-300 hover:bg-slate-800 hover:text-white transition-colors">
          <span>📬</span> Hòm thư nội bộ
        </NuxtLink>
        <button @click="handleLogout" class="w-full flex items-center gap-3 px-4 py-3 rounded-lg text-red-400 hover:bg-red-950/30 transition-colors text-left mt-10">
          <span>🚪</span> Đăng xuất
        </button>
      </nav>
    </div>

    <div class="flex-1 p-10 overflow-y-auto">
      <div class="mb-8">
        <h1 class="text-3xl font-bold text-gray-900">Bảng điều khiển hệ thống</h1>
        <p class="text-gray-500 mt-1">Chào mừng trở lại, Quản trị viên.</p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-10">
        
        <div class="bg-white p-6 rounded-2xl shadow-sm border border-gray-200 flex items-center gap-5">
          <div class="w-14 h-14 bg-blue-50 text-blue-600 rounded-xl flex items-center justify-center text-2xl shadow-inner">👥</div>
          <div>
            <p class="text-sm font-medium text-gray-400 uppercase tracking-wider">Tổng người dùng</p>
            <h3 class="text-3xl font-bold text-gray-800 mt-1">{{ stats.total_users }}</h3>
          </div>
        </div>

        <div class="bg-white p-6 rounded-2xl shadow-sm border border-gray-200 flex items-center gap-5">
          <div class="w-14 h-14 bg-purple-50 text-purple-600 rounded-xl flex items-center justify-center text-2xl shadow-inner">🧩</div>
          <div>
            <p class="text-sm font-medium text-gray-400 uppercase tracking-wider">Lượt Test Holland</p>
            <h3 class="text-3xl font-bold text-gray-800 mt-1">{{ stats.total_tests }}</h3>
          </div>
        </div>

        <div class="bg-white p-6 rounded-2xl shadow-sm border border-gray-200 flex items-center gap-5">
          <div class="w-14 h-14 bg-green-50 text-green-600 rounded-xl flex items-center justify-center text-2xl shadow-inner">📅</div>
          <div>
            <p class="text-sm font-medium text-gray-400 uppercase tracking-wider">Tổng lịch hẹn</p>
            <h3 class="text-3xl font-bold text-gray-800 mt-1">{{ stats.total_appointments }}</h3>
          </div>
        </div>

      </div>

      <div class="bg-white p-8 rounded-2xl border border-gray-200 shadow-sm">
        <h4 class="font-bold text-gray-800 mb-2">Trạng thái vận hành</h4>
        <p class="text-sm text-gray-500">Tất cả các dịch vụ (FastAPI, MySQL, Gemini AI) đang hoạt động ổn định ở trạng thái bình thường.</p>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

// Tắt layout mặc định (thanh Navbar thông thường của User) để dùng không gian riêng cho Admin
definePageMeta({
  layout: false
})

const stats = ref({ total_users: 0, total_tests: 0, total_appointments: 0 })

onMounted(async () => {
  const token = localStorage.getItem('access_token')
  if (!token) return navigateTo('/login')

  try {
    // Gọi API lấy dữ liệu thống kê từ Backend
    const data = await $fetch('http://127.0.0.1:8000/api/consultants/admin/stats', {
      headers: { 'Authorization': `Bearer ${token}` }
    })
    stats.value = data
  } catch (error) {
    console.error("Không thể tải số liệu thống kê:", error)
  }
})

const handleLogout = () => {
  localStorage.clear()
  navigateTo('/login')
}
</script>