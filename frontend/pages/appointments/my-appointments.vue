<template>
  <div class="max-w-5xl mx-auto py-12 px-4 sm:px-6 lg:px-8">
    <h1 class="text-3xl font-extrabold text-gray-900 mb-8">Lịch hẹn của tôi</h1>

    <div v-if="appointments.length === 0" class="text-center py-16 bg-white rounded-2xl shadow-sm border border-gray-100">
      <div class="w-20 h-20 bg-gray-100 rounded-full flex items-center justify-center mx-auto mb-4">
        <span class="text-3xl">📅</span>
      </div>
      <h3 class="text-xl font-bold text-gray-900 mb-2">Chưa có lịch hẹn nào</h3>
      <p class="text-gray-500 mb-8 max-w-md mx-auto">Bạn chưa đặt lịch tư vấn với chuyên gia nào. Hãy đặt lịch ngay để được tư vấn hướng nghiệp!</p>
      <NuxtLink to="/appointments/book" class="inline-block bg-blue-600 text-white px-8 py-3 rounded-xl font-bold hover:bg-blue-700 shadow-md transition-all">
        Đặt lịch ngay
      </NuxtLink>
    </div>

    <div v-else class="space-y-6">
      <div 
        v-for="appt in appointments" :key="appt.id"
        class="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 hover:shadow-md transition-shadow"
      >
        <div class="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
          <div class="flex items-center gap-4">
            <div class="w-14 h-14 rounded-full bg-blue-600 text-white flex items-center justify-center text-xl font-bold shadow-inner">
              {{ appt.consultant_name?.charAt(0).toUpperCase() || '?' }}
            </div>
            <div>
              <h3 class="text-lg font-bold text-gray-900">{{ appt.consultant_name || 'Chuyên gia tư vấn' }}</h3>
              <p class="text-sm text-gray-500">
                <span class="font-medium">{{ formatDate(appt.appointment_date) }}</span> lúc 
                <span class="font-medium">{{ appt.appointment_time }}</span>
              </p>
            </div>
          </div>
          
          <div class="flex items-center gap-3">
            <span 
              :class="statusClass(appt.status)"
              class="px-4 py-1.5 rounded-full text-sm font-semibold"
            >
              {{ statusText(appt.status) }}
            </span>
            <a 
              v-if="appt.meet_link" 
              :href="appt.meet_link" 
              target="_blank"
              class="bg-green-100 text-green-700 px-4 py-1.5 rounded-full text-sm font-semibold hover:bg-green-200 transition-colors"
            >
              Link Meet
            </a>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const appointments = ref([])

const fetchAppointments = async () => {
  const token = localStorage.getItem('access_token')
  if (!token) {
    alert('Vui lòng đăng nhập!')
    navigateTo('/login')
    return
  }

  try {
    appointments.value = await $fetch('http://127.0.0.1:8000/api/appointments/my-appointments', {
      headers: { 'Authorization': `Bearer ${token}` }
    })
  } catch (error) {
    console.error('Lỗi tải lịch hẹn:', error)
  }
}

onMounted(fetchAppointments)

const formatDate = (dateStr) => {
  if (!dateStr) return ''
  const options = { year: 'numeric', month: 'long', day: 'numeric' }
  return new Date(dateStr).toLocaleDateString('vi-VN', options)
}

const statusClass = (status) => {
  switch (status) {
    case 'Approved': return 'bg-green-100 text-green-700'
    case 'Rejected': return 'bg-red-100 text-red-700'
    case 'Pending': return 'bg-yellow-100 text-yellow-700'
    default: return 'bg-gray-100 text-gray-700'
  }
}

const statusText = (status) => {
  switch (status) {
    case 'Approved': return 'Đã duyệt ✅'
    case 'Rejected': return 'Từ chối ❌'
    case 'Pending': return 'Chờ duyệt ⏳'
    default: return status
  }
}
</script>
