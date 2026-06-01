<template>
  <div class="max-w-5xl mx-auto py-12 px-4 sm:px-6 lg:px-8">
    <h1 class="text-3xl font-extrabold text-gray-900 mb-8">Hồ sơ của tôi</h1>

    <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
      
      <!-- Cột Thông tin cá nhân -->
      <div class="md:col-span-1 bg-white p-8 rounded-2xl shadow-sm border border-gray-100 text-center">
        <div class="w-28 h-28 bg-blue-600 text-white rounded-full flex items-center justify-center text-5xl font-bold mx-auto mb-6 shadow-inner">
          {{ userInitials }}
        </div>
        <h2 class="text-2xl font-bold text-gray-900 mb-2">{{ userInfo.full_name || 'Người dùng' }}</h2>
        <p class="text-gray-500 mb-6">{{ userInfo.email || 'email@example.com' }}</p>
        
        <span class="bg-blue-50 text-blue-700 border border-blue-200 text-sm font-semibold px-4 py-1.5 rounded-full">
          {{ roleName }}
        </span>
      </div>

      <!-- Cột Kết quả Trắc nghiệm Holland -->
      <div class="md:col-span-2 bg-white p-8 rounded-2xl shadow-sm border border-gray-100">
        <h3 class="text-xl font-bold text-gray-900 mb-6 border-b pb-4">Kết quả Trắc nghiệm Holland</h3>

        <!-- Trạng thái ĐÃ LÀM BÀI -->
        <div v-if="hollandCode" class="flex flex-col items-center justify-center py-8">
          <p class="text-gray-500 text-lg mb-3">Mã Holland nổi trội của bạn là:</p>
          <div class="text-6xl font-extrabold text-blue-600 tracking-widest mb-6 drop-shadow-sm">
            {{ hollandCode }}
          </div>
          <p class="text-center text-gray-600 max-w-lg text-lg leading-relaxed mb-8">
            Dựa trên kết quả này, Trợ lý AI và các Chuyên gia Tư vấn của hệ thống sẽ đưa ra những định hướng nghề nghiệp, ngành học chính xác nhất dành riêng cho bạn.
          </p>
          <NuxtLink to="/holland-test" class="text-blue-600 hover:text-blue-800 font-medium hover:underline transition-colors">
            Làm lại bài kiểm tra
          </NuxtLink>
        </div>

        <!-- Trạng thái CHƯA LÀM BÀI -->
        <div v-else class="flex flex-col items-center justify-center py-12 text-center">
          <div class="w-20 h-20 bg-gray-100 rounded-full flex items-center justify-center mb-4">
            <span class="text-3xl">🧩</span>
          </div>
          <h4 class="text-lg font-bold text-gray-900 mb-2">Chưa có dữ liệu tính cách</h4>
          <p class="text-gray-500 mb-8 max-w-md">Bạn chưa thực hiện bài trắc nghiệm Holland nào. Hãy làm bài test để khám phá bản thân ngay nhé!</p>
          <NuxtLink to="/holland-test/start" class="bg-blue-600 text-white px-8 py-3 rounded-xl font-bold hover:bg-blue-700 shadow-md transform hover:-translate-y-0.5 transition-all">
            Bắt đầu làm bài test
          </NuxtLink>
        </div>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'

const userInfo = ref({})
const hollandCode = ref(null)

onMounted(async () => {
  // 1. Lấy thông tin cơ bản từ LocalStorage để hiển thị ngay lập tức
  const storedUser = JSON.parse(localStorage.getItem('user_info') || '{}')
  userInfo.value = storedUser

  const token = localStorage.getItem('access_token')
  if (!token) {
    navigateTo('/login')
    return
  }

  // 2. Gọi API để lấy dữ liệu mới nhất (để biết chắc chắn user đã có mã Holland chưa)
  try {
    // Lưu ý: Đảm bảo Backend của bạn có API GET /api/auth/profile để trả về thông tin user
    const res = await $fetch('http://127.0.0.1:8000/api/auth/profile', {
      headers: { 'Authorization': `Bearer ${token}` }
    })
    
    userInfo.value = res
    hollandCode.value = res.current_holland_code
    
    // Cập nhật lại LocalStorage cho đồng bộ
    localStorage.setItem('user_info', JSON.stringify(res))
    
  } catch (error) {
    console.error("Không thể tải dữ liệu hồ sơ:", error)
  }
})

// Tự động lấy chữ cái đầu tiên của tên để làm Avatar
const userInitials = computed(() => {
  return userInfo.value.full_name ? userInfo.value.full_name.charAt(0).toUpperCase() : 'U'
})

// Chuyển đổi ID Role thành Tên Role
const roleName = computed(() => {
  if (userInfo.value.role === 2) return 'Quản trị viên'
  if (userInfo.value.role === 1) return 'Chuyên gia Tư vấn'
  return 'Người dùng'
})
</script>