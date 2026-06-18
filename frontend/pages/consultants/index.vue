<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
    <div class="text-center mb-16">
      <h1 class="text-4xl font-extrabold text-blue-900 mb-4">Đội ngũ Cố vấn Chuyên gia</h1>
      <p class="text-lg text-gray-600 max-w-2xl mx-auto">
        Đồng hành cùng bạn là những chuyên gia hàng đầu trong lĩnh vực giáo dục, tâm lý học và định hướng nghề nghiệp.
      </p>
    </div>

    <div v-if="loading" class="text-center py-20 text-gray-500">Đang tải danh sách chuyên gia...</div>

    <div v-else-if="consultants.length === 0" class="text-center py-20 text-gray-500 italic">
      Chưa có chuyên gia tư vấn nào. Vui lòng quay lại sau!
    </div>

    <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 mb-20">
      
      <div 
        v-for="consultant in consultants" :key="consultant.id"
        class="bg-white rounded-xl shadow-md border border-gray-100 overflow-hidden hover:shadow-xl transition-shadow duration-300"
      >
        <div class="h-48 bg-gray-200 overflow-hidden">
          <img :src="`https://ui-avatars.com/api/?name=${consultant.full_name}&background=0D8ABC&color=fff&size=256`" alt="Chuyên gia" class="w-full h-full object-cover object-center" />
        </div>
        <div class="p-6">
          <h3 class="text-xl font-bold text-gray-900 mb-1">{{ consultant.full_name }}</h3>
          <p class="text-blue-600 font-medium text-sm mb-3">Chuyên gia tư vấn hướng nghiệp</p>
          <p class="text-gray-600 text-sm mb-6 line-clamp-3">
            Chuyên gia tư vấn giàu kinh nghiệm trong lĩnh vực định hướng nghề nghiệp và phát triển bản thân.
          </p>
          <NuxtLink :to="`/appointments/book?consultant=${consultant.id}`" class="block w-full text-center bg-blue-50 text-blue-600 font-semibold py-2 rounded-lg hover:bg-blue-600 hover:text-white transition-colors">
            Đặt lịch tư vấn
          </NuxtLink>
        </div>
      </div>

      </div>

    <hr class="border-gray-200 mb-16" />

    <div class="bg-blue-900 rounded-2xl p-10 text-center text-white shadow-lg">
      <h2 class="text-3xl font-bold mb-4">Bạn là một chuyên gia?</h2>
      <p class="text-blue-100 mb-8 max-w-2xl mx-auto text-lg">
        Hãy tham gia vào đội ngũ cố vấn của CareerGuide để cùng chúng tôi lan tỏa giá trị, định hướng tương lai cho thế hệ trẻ Việt Nam.
      </p>
      <NuxtLink to="/consultants/apply" class="inline-block bg-white text-blue-900 font-bold text-lg px-8 py-3 rounded-full shadow hover:bg-gray-100 transform hover:-translate-y-1 transition-all">
        Đăng ký trở thành Cố vấn
      </NuxtLink>
    </div>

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
