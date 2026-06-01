<template>
  <div class="max-w-7xl mx-auto py-12 px-4 sm:px-6 lg:px-8">
    
    <div class="mb-10 text-center">
      <h1 class="text-4xl font-extrabold text-blue-900 mb-4">Đặt Lịch Tư Vấn Chuyên Sâu</h1>
      <p class="text-gray-600 text-lg max-w-2xl mx-auto">
        Hoàn thiện biểu mẫu dưới đây để bắt đầu hành trình định hướng tương lai của bạn.
      </p>
    </div>

    <div class="flex flex-col lg:flex-row gap-8 items-stretch">
      
      <div class="lg:w-1/2 bg-blue-50/50 rounded-2xl p-8 border border-blue-100 shadow-sm">
        <h3 class="text-2xl font-bold text-blue-900 mb-8 uppercase tracking-wide">Tại sao cần đặt lịch tư vấn?</h3>

        <div class="space-y-6">
          <div class="flex gap-4">
            <div class="w-12 h-12 rounded-full bg-blue-200 flex items-center justify-center text-blue-700 font-bold shrink-0 shadow-sm text-lg">1</div>
            <div>
              <h4 class="font-bold text-gray-900 text-lg">Thấu hiểu bản thân</h4>
              <p class="text-gray-600 mt-1 leading-relaxed">Phân tích chuyên sâu kết quả trắc nghiệm Holland, khám phá điểm mạnh, điểm yếu và đam mê thực sự của bạn.</p>
            </div>
          </div>

          <div class="flex gap-4">
            <div class="w-12 h-12 rounded-full bg-blue-200 flex items-center justify-center text-blue-700 font-bold shrink-0 shadow-sm text-lg">2</div>
            <div>
              <h4 class="font-bold text-gray-900 text-lg">Gỡ rối thắc mắc</h4>
              <p class="text-gray-600 mt-1 leading-relaxed">Được giải đáp trực tiếp và cá nhân hóa những băn khoăn về việc chọn trường, chọn ngành, hay xu hướng thị trường.</p>
            </div>
          </div>

          <div class="flex gap-4">
            <div class="w-12 h-12 rounded-full bg-blue-200 flex items-center justify-center text-blue-700 font-bold shrink-0 shadow-sm text-lg">3</div>
            <div>
              <h4 class="font-bold text-gray-900 text-lg">Lộ trình rõ ràng</h4>
              <p class="text-gray-600 mt-1 leading-relaxed">Xây dựng kế hoạch học tập và phát triển kỹ năng cụ thể, giúp bạn tự tin bước vào cánh cửa Đại học.</p>
            </div>
          </div>
        </div>
      </div>

      <div class="lg:w-1/2 w-full">
        <div class="bg-white p-8 rounded-2xl shadow-lg border border-gray-100">
          <form @submit.prevent="submitAppointment" class="space-y-6">
            
            <div>
              <h4 class="text-base font-bold text-gray-800 mb-3 border-b pb-2">Thông tin cá nhân</h4>
              <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div>
                  <label class="block text-xs font-medium text-gray-500 mb-1 uppercase">Họ và Tên</label>
                  <input :value="userInfo.full_name" type="text" disabled class="w-full px-3 py-2 bg-gray-50 rounded border border-gray-200 text-gray-700 cursor-not-allowed font-medium" />
                </div>
                <div>
                  <label class="block text-xs font-medium text-gray-500 mb-1 uppercase">Ngày sinh</label>
                  <input :value="userInfo.dob || 'Chưa cập nhật'" type="text" disabled class="w-full px-3 py-2 bg-gray-50 rounded border border-gray-200 text-gray-700 cursor-not-allowed font-medium" />
                </div>
                <div>
                  <label class="block text-xs font-medium text-gray-500 mb-1 uppercase">Giới tính</label>
                  <input :value="userInfo.gender || 'Chưa cập nhật'" type="text" disabled class="w-full px-3 py-2 bg-gray-50 rounded border border-gray-200 text-gray-700 cursor-not-allowed font-medium" />
                </div>
              </div>
            </div>

            <div>
              <h4 class="text-base font-bold text-gray-800 mb-3 border-b pb-2">Chi tiết cuộc hẹn</h4>
              <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div class="md:col-span-2">
                  <label class="block text-sm font-medium text-gray-700 mb-1">Hình thức tư vấn <span class="text-red-500">*</span></label>
                  <select v-model="form.format" class="w-full px-3 py-2.5 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 outline-none">
                    <option value="Trực tuyến">Trực tuyến</option>
                    <option value="Trực tiếp">Trực tiếp</option>
                  </select>
                </div>
                <div>
                  <label class="block text-sm font-medium text-gray-700 mb-1">Ngày hẹn <span class="text-red-500">*</span></label>
                  <input v-model="form.appointment_date" type="date" required :min="today" class="w-full px-3 py-2.5 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 outline-none" />
                </div>
                <div>
                  <label class="block text-sm font-medium text-gray-700 mb-1">Giờ hẹn <span class="text-red-500">*</span></label>
                  <input v-model="form.appointment_time" type="time" required class="w-full px-3 py-2.5 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 outline-none" />
                </div>
              </div>
            </div>

            <div>
              <h4 class="text-base font-bold text-gray-800 mb-3 border-b pb-2">Vướng mắc của bạn</h4>
              <textarea v-model="form.notes" rows="4" class="w-full px-3 py-2.5 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 outline-none" placeholder="Hãy mô tả ngắn gọn băn khoăn của bạn..."></textarea>
            </div>

            <div class="pt-2">
              <button type="submit" class="w-full bg-blue-600 text-white font-semibold py-3 rounded-lg shadow hover:bg-blue-700 transition-colors flex items-center justify-center gap-2">
                <span>Gửi Yêu Cầu Đặt Lịch</span>
              </button>
            </div>

          </form>
        </div>
      </div>
      
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const today = new Date().toISOString().split('T')[0]

const userInfo = ref({
  full_name: '',
  dob: '',
  gender: ''
})

const form = reactive({
  consultant_id: null,
  appointment_date: '',
  appointment_time: '',
  format: 'Trực tuyến',
  notes: ''
})

onMounted(() => {
  if (route.query.consultant) {
    form.consultant_id = parseInt(route.query.consultant)
  } else {
    form.consultant_id = 1 
  }

  const storedUser = localStorage.getItem('user_info')
  if (storedUser) {
    userInfo.value = JSON.parse(storedUser)
  } else {
    alert("Vui lòng đăng nhập để đặt lịch!")
    navigateTo('/login')
  }
})

const submitAppointment = async () => {
  const token = localStorage.getItem('access_token')
  if (!token) return

  const finalNotes = `[Hình thức: ${form.format}]\n${form.notes}`

  try {
    const res = await $fetch('http://127.0.0.1:8000/api/appointments/book', {
      method: 'POST',
      headers: { 'Authorization': `Bearer ${token}` },
      body: {
        consultant_id: form.consultant_id,
        appointment_date: form.appointment_date,
        appointment_time: form.appointment_time,
        notes: finalNotes
      }
    })
    
    alert('Đặt lịch thành công! Vui lòng chờ chuyên gia xác nhận.')
    navigateTo('/appointments/my-appointments')
  } catch (error) {
    alert('Lỗi đặt lịch: ' + (error.data?.detail || 'Hệ thống đang bận'))
  }
}
</script>