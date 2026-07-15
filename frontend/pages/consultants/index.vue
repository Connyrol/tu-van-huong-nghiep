<template>
  <div class="bg-gray-50 min-h-screen pb-16">
    
    <!-- HEADER -->
    <section class="bg-white py-16 px-4 border-b border-gray-200">
      <div class="max-w-7xl mx-auto text-center">
        <h1 class="text-4xl md:text-5xl font-extrabold text-blue-900 mb-6 tracking-tight">Đội ngũ Cố vấn Chuyên gia</h1>
        <p class="text-lg text-gray-600 max-w-2xl mx-auto font-medium">
          Đồng hành cùng bạn là những chuyên gia hàng đầu trong lĩnh vực giáo dục, tâm lý học và định hướng nghề nghiệp.
        </p>
      </div>
    </section>

    <!-- DANH SÁCH CHUYÊN GIA -->
    <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
      <div v-if="loading" class="text-center py-20 text-gray-500 font-medium animate-pulse">Đang tải danh sách chuyên gia...</div>
      <div v-else-if="consultants.length === 0" class="text-center py-20 text-gray-500 italic">
        Chưa có chuyên gia tư vấn nào. Vui lòng quay lại sau!
      </div>
      <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
        
        <!-- Consultant Card -->
        <div 
          v-for="consultant in consultants" :key="consultant.id"
          class="bg-white rounded-3xl shadow-sm border border-gray-100 overflow-hidden hover:shadow-xl transition-all duration-300 flex flex-col hover:-translate-y-1"
        >
          <!-- Khung trên chứa Avatar tròn -->
          <div class="bg-gradient-to-b from-blue-50 to-white pt-10 pb-4 flex justify-center border-b border-gray-50">
            <div class="w-32 h-32 rounded-full border-4 border-white shadow-md overflow-hidden bg-gray-200">
              <img :src="`https://ui-avatars.com/api/?name=${consultant.full_name}&background=0D8ABC&color=fff&size=256`" alt="Chuyên gia" class="w-full h-full object-cover" />
            </div>
          </div>
          
          <div class="p-8 flex-1 flex flex-col text-center">
            <h3 class="text-2xl font-bold text-gray-900 mb-2">{{ consultant.full_name }}</h3>
            <p class="text-blue-600 font-semibold text-sm mb-4 uppercase tracking-wider">Chuyên gia tư vấn hướng nghiệp</p>
            <p class="text-gray-600 text-sm mb-8 line-clamp-3 flex-1">
              Chuyên gia tư vấn với nhiều năm kinh nghiệm thực chiến trong lĩnh vực đánh giá năng lực, định hướng nghề nghiệp và phát triển tiềm năng cá nhân.
            </p>
            <NuxtLink :to="`/appointments/book?consultant=${consultant.id}`" class="block w-full text-center bg-blue-600 text-white font-bold py-3 rounded-xl hover:bg-blue-700 transition-colors shadow-sm">
              Đặt lịch tư vấn
            </NuxtLink>
          </div>
        </div>

      </div>
    </section>

    <!-- BANNER ĐĂNG KÝ CỐ VẤN -->
    <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="bg-blue-900 rounded-[2.5rem] overflow-hidden flex flex-col md:flex-row shadow-2xl">
        <!-- Cột Ảnh Trái -->
        <div class="md:w-5/12 lg:w-1/2 h-64 md:h-auto">
          <!-- Thay link ảnh tùy ý -->
          <img src="https://sece.xmu.edu.my/sites/default/files/paragraph/image/2024-07/group-portrait-asian-business-people%201.png" alt="Chuyên gia giáo dục" class="w-full h-full object-cover opacity-90 hover:opacity-100 transition-opacity duration-500" />
        </div>
        <!-- Cột Text Phải -->
        <div class="md:w-7/12 lg:w-1/2 p-10 md:p-16 flex flex-col justify-center">
          <h2 class="text-3xl lg:text-4xl font-extrabold text-white mb-6 leading-tight">Bạn là một chuyên gia?</h2>
          <p class="text-blue-100 mb-10 text-lg leading-relaxed font-medium">
            Hãy tham gia vào đội ngũ cố vấn của CareerGuide để cùng chúng tôi lan tỏa giá trị, chắp cánh đam mê và định hướng tương lai vững chắc cho thế hệ trẻ Việt Nam.
          </p>
          <NuxtLink to="/consultants/apply" class="self-start bg-white text-blue-900 font-extrabold text-lg px-8 py-4 rounded-full shadow-lg hover:bg-blue-50 transform hover:-translate-y-1 transition-all">
            Đăng ký trở thành Cố vấn
          </NuxtLink>
        </div>
      </div>
    </section>

  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const consultants = ref([])
const loading = ref(true)

onMounted(async () => {
  try {
    const data = await $fetch('http://127.0.0.1:8000/api/consultants/list')
    consultants.value = data
  } catch (error) {
    console.error("Lỗi tải danh sách chuyên gia:", error)
  } finally {
    loading.value = false
  }
})
</script>