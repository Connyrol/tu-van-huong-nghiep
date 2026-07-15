<template>
  <div class="min-h-screen bg-gray-100 flex">
    
    <div class="w-64 bg-slate-900 text-white flex flex-col shrink-0">
      <div class="p-6 border-b border-slate-800">
        <h2 class="text-xl font-bold tracking-wider text-blue-400">ADMIN PORTAL</h2>
        <p class="text-xs text-slate-400 mt-1">Hệ thống CareerGuide</p>
      </div>
      
      <nav class="flex-1 p-4 space-y-2">
        <NuxtLink to="/admin" class="flex items-center gap-3 px-4 py-3 rounded-lg text-slate-300 hover:bg-slate-800 hover:text-white transition-colors">
          <span>📊</span> Tổng quan (Dashboard)
        </NuxtLink>
        <NuxtLink to="/admin/applications" class="flex items-center gap-3 px-4 py-3 rounded-lg bg-blue-600 text-white font-medium">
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

    <div class="flex-1 p-10 overflow-y-auto relative">
      <h1 class="text-3xl font-bold text-gray-900 mb-8">Quản lý đơn đăng ký Tư Vấn Viên</h1>
      
      <div class="bg-white shadow-sm rounded-xl border border-gray-200 overflow-hidden">
        <table class="w-full text-left border-collapse">
          <thead>
            <tr class="bg-gray-100 text-gray-600 uppercase text-sm">
              <th class="py-4 px-6 border-b">ID</th>
              <th class="py-4 px-6 border-b">Ứng viên</th>
              <th class="py-4 px-6 border-b">Chuyên môn</th>
              <th class="py-4 px-6 border-b">Kinh nghiệm</th>
              <th class="py-4 px-6 border-b text-center">Hành động</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="app in applications" :key="app.id" class="hover:bg-gray-50 border-b border-gray-100 transition-colors">
              <td class="py-4 px-6 font-medium text-gray-900">#{{ app.id }}</td>
              <td class="py-4 px-6">
                <div class="font-bold text-blue-900">{{ app.full_name }}</div>
                <div class="text-sm text-gray-500">{{ app.email }}</div>
              </td>
              <td class="py-4 px-6 text-gray-700">{{ app.specialization }}</td>
              <td class="py-4 px-6 text-gray-700">{{ app.experience_years }} năm</td>
              <td class="py-4 px-6 text-center">
                <button @click="openModal(app)" class="bg-blue-100 text-blue-700 px-4 py-2 rounded-lg font-semibold hover:bg-blue-200 transition-colors">
                  Xem chi tiết
                </button>
              </td>
            </tr>
            <tr v-if="applications.length === 0">
              <td colspan="5" class="py-10 text-center text-gray-500 italic">Không có đơn đăng ký nào chờ duyệt.</td>
            </tr>
          </tbody>
        </table>
      </div>

      <div v-if="selectedApp" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50 animate-fade-in">
        <div class="bg-white rounded-2xl shadow-2xl max-w-2xl w-full p-8 relative">
          <button @click="selectedApp = null" class="absolute top-4 right-4 text-gray-400 hover:text-red-500 text-2xl">&times;</button>
          
          <h2 class="text-2xl font-bold text-blue-900 mb-6 border-b pb-4">Chi tiết hồ sơ</h2>
          <div class="grid grid-cols-2 gap-4 mb-6 text-gray-800">
            <p><span class="font-semibold text-gray-500">Họ tên:</span> {{ selectedApp.full_name }}</p>
            <p><span class="font-semibold text-gray-500">Email:</span> {{ selectedApp.email }}</p>
            <p><span class="font-semibold text-gray-500">Ngày sinh:</span> {{ selectedApp.dob }}</p>
            <p><span class="font-semibold text-gray-500">Giới tính:</span> {{ selectedApp.gender }}</p>
            <p><span class="font-semibold text-gray-500">Trường tốt nghiệp:</span> {{ selectedApp.school }}</p>
            <p><span class="font-semibold text-gray-500">Kinh nghiệm:</span> {{ selectedApp.experience_years }} năm</p>
          </div>
          <div class="mb-8">
            <p class="font-semibold text-gray-500 mb-2">Mô tả bản thân:</p>
            <p class="bg-gray-50 p-4 rounded-lg border text-sm italic">{{ selectedApp.description }}</p>
          </div>

          <div v-if="!showApproveForm" class="flex gap-4">
            <button @click="showApproveForm = true" class="flex-1 bg-green-600 text-white font-bold py-3 rounded-xl hover:bg-green-700">Phê duyệt & Gửi link Meet</button>
            <button @click="processApp('Rejected')" class="flex-1 bg-red-100 text-red-700 font-bold py-3 rounded-xl hover:bg-red-200">Từ chối hồ sơ</button>
          </div>

          <div v-if="showApproveForm" class="bg-blue-50 p-6 rounded-xl border border-blue-100 animate-fade-in">
            <h3 class="font-bold text-blue-900 mb-4">Lên lịch Phỏng vấn / Training</h3>
            <div class="grid grid-cols-2 gap-4 mb-4">
              <input v-model="approveData.date" type="date" required class="px-4 py-2 rounded-lg border focus:ring-2 focus:ring-blue-500" />
              <input v-model="approveData.time" type="time" required class="px-4 py-2 rounded-lg border focus:ring-2 focus:ring-blue-500" />
            </div>
            <select v-model="approveData.format" class="w-full px-4 py-2 rounded-lg border mb-4 focus:ring-2 focus:ring-blue-500">
              <option value="Trực tuyến">Trực tuyến</option>
              <option value="Trực tiếp">Trực tiếp</option>
            </select>
            <div class="flex gap-4">
              <button @click="processApp('Approved')" class="flex-1 bg-blue-600 text-white font-bold py-3 rounded-lg hover:bg-blue-700">Xác nhận Duyệt</button>
              <button @click="showApproveForm = false" class="px-6 bg-gray-200 font-bold text-gray-700 rounded-lg hover:bg-gray-300">Hủy</button>
            </div>
          </div>

        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'

// Tắt layout mặc định (thanh Navbar của User)
definePageMeta({
  layout: false
})

const applications = ref([])
const selectedApp = ref(null)
const showApproveForm = ref(false)

const approveData = reactive({ date: '', time: '', format: 'Trực tuyến' })

const fetchApps = async () => {
  const token = localStorage.getItem('access_token')
  try {
    applications.value = await $fetch('http://127.0.0.1:8000/api/consultants/admin/applications', {
      headers: { 'Authorization': `Bearer ${token}` }
    })
  } catch (e) {
    alert("Lỗi tải danh sách: " + (e.data?.detail || e.message))
  }
}

onMounted(fetchApps)

const openModal = (app) => {
  selectedApp.value = app
  showApproveForm.value = false
}

const processApp = async (status) => {
  if (status === 'Rejected' && !confirm('Bạn chắc chắn muốn TỪ CHỐI hồ sơ này?')) return
  if (status === 'Approved' && (!approveData.date || !approveData.time)) {
    alert("Vui lòng nhập ngày giờ phỏng vấn!"); return;
  }

  const token = localStorage.getItem('access_token')
  try {
    await $fetch(`http://127.0.0.1:8000/api/consultants/admin/applications/${selectedApp.value.id}/review`, {
      method: 'POST',
      headers: { 'Authorization': `Bearer ${token}` },
      body: { status, ...approveData }
    })
    
    alert(`Đã ${status === 'Approved' ? 'Duyệt' : 'Từ chối'} thành công! Thư đã được tự động gửi đi.`)
    selectedApp.value = null // Đóng modal
    fetchApps() // Tải lại danh sách ngay lập tức
  } catch (e) {
    alert("Lỗi xử lý: " + (e.data?.detail || e.message))
  }
}

// Xử lý nút Đăng xuất trên Sidebar
const handleLogout = () => {
  localStorage.clear()
  navigateTo('/login')
}
</script>

<style scoped>
.animate-fade-in { animation: fadeIn 0.3s ease-out forwards; }
@keyframes fadeIn { from { opacity: 0; transform: translateY(-10px); } to { opacity: 1; transform: translateY(0); } }
</style>