<template>
  <div class="max-w-5xl mx-auto py-12 px-4 sm:px-6 lg:px-8">
    <h1 class="text-3xl font-extrabold text-blue-900 mb-8">Quản lý lịch hẹn</h1>

    <div v-if="loading" class="text-center py-20 text-gray-500">Đang tải danh sách...</div>

    <div v-else-if="requests.length === 0" class="text-center py-16 bg-white rounded-2xl shadow-sm border border-gray-100">
      <div class="w-20 h-20 bg-gray-100 rounded-full flex items-center justify-center mx-auto mb-4">
        <span class="text-3xl">📅</span>
      </div>
      <h3 class="text-xl font-bold text-gray-900 mb-2">Không có yêu cầu mới</h3>
      <p class="text-gray-500 max-w-md mx-auto">Hiện tại không có lịch hẹn nào đang chờ bạn duyệt.</p>
    </div>

    <div v-else class="space-y-6">
      <div 
        v-for="req in requests" :key="req.id"
        class="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 hover:shadow-md transition-shadow"
      >
        <div class="flex flex-col md:flex-row md:items-start md:justify-between gap-4">
          <div class="flex-1">
            <div class="flex items-center gap-3 mb-3">
              <div class="w-12 h-12 rounded-full bg-blue-600 text-white flex items-center justify-center text-lg font-bold shadow-inner">
                {{ req.user_name?.charAt(0).toUpperCase() || '?' }}
              </div>
              <div>
                <h3 class="text-lg font-bold text-gray-900">{{ req.user_name }}</h3>
                <p class="text-sm text-gray-500">{{ req.user_email }}</p>
              </div>
            </div>
            
            <div class="flex flex-wrap gap-4 mb-3 text-sm">
              <span class="bg-blue-50 text-blue-700 px-3 py-1 rounded-full font-medium">
                {{ formatDate(req.appointment_date) }}
              </span>
              <span class="bg-purple-50 text-purple-700 px-3 py-1 rounded-full font-medium">
                {{ req.appointment_time }}
              </span>
            </div>

            <div v-if="req.notes" class="bg-gray-50 p-3 rounded-lg border border-gray-100 text-sm text-gray-600 whitespace-pre-line">
              {{ req.notes }}
            </div>
          </div>

          <div class="flex flex-col gap-2 md:items-end shrink-0">
            <button @click="openApproveModal(req)" class="bg-green-600 text-white px-5 py-2 rounded-lg font-semibold hover:bg-green-700 transition-colors shadow-sm text-sm">
              ✅ Duyệt
            </button>
            <button @click="rejectAppointment(req)" class="bg-red-100 text-red-700 px-5 py-2 rounded-lg font-semibold hover:bg-red-200 transition-colors text-sm">
              ❌ Từ chối
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Modal duyệt lịch -->
    <div v-if="showModal" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
      <div class="bg-white rounded-2xl shadow-2xl max-w-md w-full p-8 relative">
        <button @click="showModal = false" class="absolute top-4 right-4 text-gray-400 hover:text-red-500 text-2xl">&times;</button>
        
        <h3 class="text-xl font-bold text-blue-900 mb-4 border-b pb-3">Duyệt lịch hẹn</h3>
        <p class="text-gray-600 mb-4">
          Duyệt lịch hẹn của <strong>{{ selectedReq?.user_name }}</strong> vào 
          <strong>{{ formatDate(selectedReq?.appointment_date) }}</strong> lúc <strong>{{ selectedReq?.appointment_time }}</strong>
        </p>
        
        <form @submit.prevent="approveAppointment">
          <div class="mb-4">
            <label class="block text-sm font-bold text-gray-700 mb-2">Link Google Meet</label>
            <input v-model="meetLink" type="url" required class="w-full px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 outline-none" placeholder="https://meet.google.com/xxx-xxxx-xxx" />
          </div>
          <button type="submit" class="w-full bg-green-600 text-white font-bold py-3 rounded-lg hover:bg-green-700 transition-colors shadow-sm">
            ✅ Xác nhận Duyệt & Gửi link
          </button>
        </form>
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const requests = ref([])
const loading = ref(true)
const showModal = ref(false)
const selectedReq = ref(null)
const meetLink = ref('')

const fetchRequests = async () => {
  const token = localStorage.getItem('access_token')
  if (!token) return navigateTo('/login')

  try {
    requests.value = await $fetch('http://127.0.0.1:8000/api/appointments/requests', {
      headers: { 'Authorization': `Bearer ${token}` }
    })
  } catch (error) {
    console.error("Lỗi tải yêu cầu:", error)
  } finally {
    loading.value = false
  }
}

onMounted(fetchRequests)

const openApproveModal = (req) => {
  selectedReq.value = req
  meetLink.value = ''
  showModal.value = true
}

const approveAppointment = async () => {
  const token = localStorage.getItem('access_token')
  try {
    await $fetch(`http://127.0.0.1:8000/api/appointments/${selectedReq.value.id}/status`, {
      method: 'PUT',
      headers: { 'Authorization': `Bearer ${token}` },
      body: { status: 'Approved', meet_link: meetLink.value }
    })
    alert('✅ Đã duyệt lịch hẹn thành công!')
    showModal.value = false
    fetchRequests()
  } catch (error) {
    alert('Lỗi: ' + (error.data?.detail || error.message))
  }
}

const rejectAppointment = async (req) => {
  if (!confirm(`Bạn chắc chắn muốn TỪ CHỐI lịch hẹn của ${req.user_name}?`)) return

  const token = localStorage.getItem('access_token')
  try {
    await $fetch(`http://127.0.0.1:8000/api/appointments/${req.id}/status`, {
      method: 'PUT',
      headers: { 'Authorization': `Bearer ${token}` },
      body: { status: 'Rejected' }
    })
    alert('Đã từ chối lịch hẹn.')
    fetchRequests()
  } catch (error) {
    alert('Lỗi: ' + (error.data?.detail || error.message))
  }
}

const formatDate = (dateStr) => {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleDateString('vi-VN', { year: 'numeric', month: 'long', day: 'numeric' })
}
</script>
