<template>
  <div class="max-w-5xl mx-auto py-12 px-4 sm:px-6 lg:px-8">
    <h1 class="text-3xl font-extrabold text-gray-900 mb-8">Hồ sơ của tôi</h1>

    <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
      
      <div class="md:col-span-1 bg-white p-8 rounded-2xl shadow-sm border border-gray-100 text-center relative">
        <div class="w-28 h-28 bg-blue-600 text-white rounded-full flex items-center justify-center text-5xl font-bold mx-auto mb-6 shadow-inner">
          {{ userInitials }}
        </div>
        <h2 class="text-2xl font-bold text-gray-900 mb-2">{{ userInfo.full_name || 'Người dùng' }}</h2>
        <span class="bg-blue-50 text-blue-700 border border-blue-200 text-sm font-semibold px-4 py-1.5 rounded-full inline-block mb-4">
          {{ roleName }}
        </span>
        
        <button @click="openUpdateModal" class="block w-full py-2 text-sm text-blue-600 font-bold hover:bg-blue-50 rounded-lg transition-colors border border-transparent hover:border-blue-200 mt-2">
          ⚙️ Cập nhật thông tin
        </button>

        <div class="mt-6 border-t border-gray-100 pt-6 text-left space-y-3">
          <div>
            <p class="text-xs font-bold text-gray-400 uppercase tracking-wider">Email</p>
            <p class="text-gray-800 font-medium">{{ userInfo.email || 'email@example.com' }}</p>
          </div>
          <div>
            <p class="text-xs font-bold text-gray-400 uppercase tracking-wider">Ngày sinh</p>
            <p class="text-gray-800 font-medium">{{ userInfo.dob ? formatDate(userInfo.dob) : 'Chưa cập nhật ⚠️' }}</p>
          </div>
          <div>
            <p class="text-xs font-bold text-gray-400 uppercase tracking-wider">Giới tính</p>
            <p class="text-gray-800 font-medium">{{ userInfo.gender || 'Chưa cập nhật ⚠️' }}</p>
          </div>
        </div>
      </div>

      <div class="md:col-span-2 bg-white p-8 rounded-2xl shadow-sm border border-gray-100">
        <h3 class="text-xl font-bold text-gray-900 mb-6 border-b pb-4">Kết quả Trắc nghiệm Holland</h3>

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

    <div v-if="showModal" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50 animate-fade-in">
      <div class="bg-white rounded-2xl shadow-2xl max-w-md w-full p-8 relative">
        <button @click="showModal = false" class="absolute top-4 right-4 text-gray-400 hover:text-red-500 text-2xl">&times;</button>
        
        <h3 class="text-xl font-bold text-blue-900 mb-6 border-b pb-3">Cập nhật thông tin</h3>
        
        <form @submit.prevent="handleUpdateProfile" class="space-y-5">
          <div>
            <label class="block text-sm font-bold text-gray-700 mb-1">Họ và tên</label>
            <input v-model="editForm.full_name" type="text" required class="w-full px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 outline-none" />
          </div>
          
          <div>
            <label class="block text-sm font-bold text-gray-700 mb-1">Email</label>
            <input :value="userInfo.email" type="email" disabled class="w-full px-4 py-2.5 border border-gray-200 rounded-lg bg-gray-100 text-gray-500 cursor-not-allowed" />
            <p class="text-xs text-gray-400 mt-1">* Email đăng nhập không thể thay đổi</p>
          </div>
          
          <div>
            <label class="block text-sm font-bold text-gray-700 mb-1">Ngày sinh</label>
            <input v-model="editForm.dob" type="date" required class="w-full px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 outline-none" />
          </div>
          
          <div>
            <label class="block text-sm font-bold text-gray-700 mb-2">Giới tính</label>
            <div class="flex gap-6">
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" v-model="editForm.gender" value="Nam" class="text-blue-600 focus:ring-blue-500" /> Nam
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" v-model="editForm.gender" value="Nữ" class="text-blue-600 focus:ring-blue-500" /> Nữ
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" v-model="editForm.gender" value="Khác" class="text-blue-600 focus:ring-blue-500" /> Khác
              </label>
            </div>
          </div>
          
          <div class="flex gap-3 pt-4">
            <button type="submit" class="flex-1 bg-blue-600 text-white font-bold py-3 rounded-lg hover:bg-blue-700 transition-colors shadow-sm">Lưu thay đổi</button>
            <button type="button" @click="showModal = false" class="px-6 bg-gray-200 text-gray-700 font-bold py-3 rounded-lg hover:bg-gray-300 transition-colors">Hủy</button>
          </div>
        </form>
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'

const userInfo = ref({})
const hollandCode = ref(null)

// Các biến quản lý Modal
const showModal = ref(false)
const editForm = reactive({
  full_name: '',
  dob: '',
  gender: 'Nam'
})

onMounted(async () => {
  const token = localStorage.getItem('access_token')
  if (!token) {
    navigateTo('/login')
    return
  }

  try {
    const res = await $fetch('http://127.0.0.1:8000/api/auth/profile', {
      headers: { 'Authorization': `Bearer ${token}` }
    })
    
    userInfo.value = res
    hollandCode.value = res.current_holland_code
    localStorage.setItem('user_info', JSON.stringify(res))
    
  } catch (error) {
    console.error("Không thể tải dữ liệu hồ sơ:", error)
  }
})

// Mở Modal và điền sẵn dữ liệu hiện tại vào Form
const openUpdateModal = () => {
  editForm.full_name = userInfo.value.full_name
  editForm.dob = userInfo.value.dob || ''
  editForm.gender = userInfo.value.gender || 'Nam'
  showModal.value = true
}

// Gọi API cập nhật dữ liệu
const handleUpdateProfile = async () => {
  const token = localStorage.getItem('access_token')
  try {
    const res = await $fetch('http://127.0.0.1:8000/api/auth/update-profile', {
      method: 'PUT',
      headers: { 'Authorization': `Bearer ${token}` },
      body: editForm
    })
    
    alert('🎉 Cập nhật thông tin thành công!')
    showModal.value = false
    
    // Cập nhật lại UI ngay lập tức
    userInfo.value.full_name = res.user.full_name
    userInfo.value.dob = res.user.dob
    userInfo.value.gender = res.user.gender
    
    // Lưu lại LocalStorage
    localStorage.setItem('user_info', JSON.stringify(userInfo.value))
    
  } catch (error) {
    alert('Lỗi cập nhật: ' + (error.data?.detail || error.message))
  }
}

// Hàm format ngày sinh ra định dạng Việt Nam
const formatDate = (dateString) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  return date.toLocaleDateString('vi-VN', { day: '2-digit', month: '2-digit', year: 'numeric' })
}

const userInitials = computed(() => {
  return userInfo.value.full_name ? userInfo.value.full_name.charAt(0).toUpperCase() : 'U'
})

const roleName = computed(() => {
  if (userInfo.value.role === 'Admin') return 'Quản trị viên'
  if (userInfo.value.role === 'Consultant') return 'Chuyên gia Tư vấn'
  return 'Người dùng'
})
</script>

<style scoped>
.animate-fade-in { animation: fadeIn 0.25s ease-out forwards; }
@keyframes fadeIn { from { opacity: 0; transform: scale(0.95) translateY(-10px); } to { opacity: 1; transform: scale(1) translateY(0); } }
</style>