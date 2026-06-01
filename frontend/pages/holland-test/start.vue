<template>
  <div class="max-w-5xl mx-auto py-12 px-4">
    
    <!-- PHẦN 1: GIAO DIỆN LÀM BÀI TRẮC NGHIỆM -->
    <div v-if="!isFinished">
      
      <!-- Tiêu đề và Hướng dẫn -->
      <div class="text-center mb-10">
        <h1 class="text-3xl font-extrabold text-blue-900 uppercase">Trắc nghiệm ngành nghề</h1>
        <h2 class="text-2xl font-bold text-gray-700 mt-1 mb-4">Mật mã Holland</h2>
        <p class="text-gray-600 font-medium text-lg mb-8">Hãy chọn mức độ phù hợp của từng phát biểu với bạn.</p>
        
        <!-- Bảng chú giải (Legend) giống ảnh mẫu -->
        <div class="flex justify-center gap-6 sm:gap-12 max-w-2xl mx-auto">
          <div v-for="opt in likertOptions" :key="'legend-'+opt.value" class="flex flex-col items-center w-20">
            <div :class="`w-14 h-14 rounded-full border-[3px] mb-3 ${opt.baseClass}`"></div>
            <span class="text-sm font-semibold text-gray-700 leading-tight text-center">{{ opt.label }}</span>
          </div>
        </div>
      </div>
      
      <!-- Danh sách câu hỏi -->
      <form @submit.prevent="submitTest" class="space-y-6">
        <div v-for="(q, index) in questions" :key="q.id" class="bg-white p-8 rounded-2xl shadow-sm border border-gray-100 transition-all hover:shadow-md">
          <p class="text-xl font-medium text-gray-800 mb-8 text-center">{{ index + 1 }}. {{ q.content }}</p>
          
          <!-- 5 Hình tròn lựa chọn -->
          <div class="flex justify-center gap-6 sm:gap-12 max-w-2xl mx-auto">
            <label v-for="opt in likertOptions" :key="opt.value" class="relative cursor-pointer group flex items-center justify-center">
              <!-- Input ẩn -->
              <input type="radio" :name="'q'+q.id" :value="opt.value" v-model="answers[q.id]" required class="hidden peer" />
              
              <!-- Vòng tròn hiển thị -->
              <div 
                :class="[
                  'w-14 h-14 rounded-full border-[3px] transition-all duration-200 flex items-center justify-center shadow-sm',
                  answers[q.id] === opt.value ? opt.selectedClass : opt.baseClass + ' hover:brightness-95'
                ]"
              >
                <!-- Dấu tích (Chỉ hiện khi được chọn) -->
                <svg v-if="answers[q.id] === opt.value" xmlns="http://www.w3.org/2000/svg" class="h-8 w-8 text-gray-900" viewBox="0 0 20 20" fill="currentColor">
                  <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd" />
                </svg>
              </div>
            </label>
          </div>
        </div>

        <div class="pt-8 text-center">
          <button type="submit" class="bg-blue-600 text-white font-bold text-xl px-12 py-4 rounded-full hover:bg-blue-700 shadow-xl transition-transform transform hover:-translate-y-1">
            Nộp bài và nhận kết quả
          </button>
        </div>
      </form>
    </div>

    <!-- PHẦN 2: GIAO DIỆN KẾT QUẢ SAU KHI NỘP BÀI -->
    <div v-else class="animate-fade-in-up">
      <div class="text-center mb-10">
        <h1 class="text-4xl font-extrabold text-blue-900 mb-4">Kết quả Trắc nghiệm Holland của bạn</h1>
        <p class="text-gray-600 text-lg">Dưới đây là thống kê điểm số và mã tính cách đại diện cho bạn.</p>
      </div>

      <div class="flex flex-col lg:flex-row gap-8 items-start">
        
        <!-- Cột Trái: Bảng thống kê điểm số (Bar Chart) -->
        <div class="lg:w-1/3 w-full bg-white p-6 rounded-2xl shadow-md border border-gray-100 sticky top-24">
          <h3 class="text-xl font-bold text-gray-800 mb-6 border-b pb-3">Thống kê điểm số</h3>
          <div class="space-y-5">
            <div v-for="(score, type) in resultScores" :key="type">
              <div class="flex justify-between text-sm font-bold mb-1 text-gray-700">
                <span>{{ type }} - {{ getTypeName(type) }}</span>
                <span>{{ score }} đ</span>
              </div>
              <div class="w-full bg-gray-200 rounded-full h-2.5">
                <div class="h-2.5 rounded-full" :class="getTypeColor(type)" :style="{ width: Math.max((score / 10) * 100, 5) + '%' }"></div>
              </div>
            </div>
          </div>
        </div>

        <!-- Cột Phải: Kết quả 3 chữ cái & Giải thích -->
        <div class="lg:w-2/3 w-full space-y-6">
          <div class="bg-blue-50 border border-blue-100 p-8 rounded-2xl text-center shadow-sm">
            <p class="text-gray-600 font-medium mb-2 uppercase tracking-widest">Mã Holland của bạn là</p>
            <div class="text-6xl font-black text-blue-700 tracking-widest drop-shadow-md mb-2">
              {{ finalCode }}
            </div>
          </div>

          <h3 class="text-2xl font-bold text-gray-800 pt-4">Phân tích chi tiết:</h3>
          
          <div v-for="letter in finalCode.split('')" :key="letter" class="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 flex gap-6 hover:shadow-md transition-shadow">
            <div class="w-16 h-16 shrink-0 rounded-full flex items-center justify-center text-2xl font-black text-white shadow-inner" :class="getTypeColor(letter)">
              {{ letter }}
            </div>
            <div>
              <h4 class="text-xl font-bold text-gray-900 mb-2">{{ getTypeName(letter) }}</h4>
              <p class="text-gray-600 leading-relaxed">{{ getTypeDesc(letter) }}</p>
            </div>
          </div>

          <div class="mt-8 text-center pt-8 border-t">
            <NuxtLink to="/appointments/book" class="inline-block bg-blue-900 text-white font-bold px-8 py-3 rounded-full hover:bg-blue-800 shadow transition-colors">
              Đặt lịch chuyên gia để giải mã sâu hơn
            </NuxtLink>
            <NuxtLink to="/chat" class="inline-block bg-white text-blue-900 font-bold border-2 border-blue-900 px-8 py-3 rounded-full hover:bg-blue-50 ml-4 shadow transition-colors">
              Hỏi Trợ lý AI ngay
            </NuxtLink>
          </div>
        </div>

      </div>
    </div>

  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const questions = ref([])
const answers = ref({})

const isFinished = ref(false)
const resultScores = ref({})
const finalCode = ref('')

// Cấu hình 5 lựa chọn với màu nền nhạt (baseClass) và màu nền đậm khi chọn (selectedClass)
const likertOptions = [
  { value: -2, label: 'Rất không\nđồng ý', baseClass: 'border-red-400 bg-red-50', selectedClass: 'bg-red-400 border-red-400' },
  { value: -1, label: 'Không\nđồng ý', baseClass: 'border-orange-300 bg-orange-50', selectedClass: 'bg-orange-300 border-orange-300' },
  { value: 0, label: 'Trung lập', baseClass: 'border-gray-300 bg-gray-50', selectedClass: 'bg-gray-300 border-gray-300' },
  { value: 1, label: 'Đồng ý', baseClass: 'border-green-400 bg-green-50', selectedClass: 'bg-green-400 border-green-400' },
  { value: 2, label: 'Rất\nđồng ý', baseClass: 'border-teal-400 bg-teal-50', selectedClass: 'bg-teal-400 border-teal-400' }
]

const hollandDict = {
  'R': { name: 'Kỹ thuật (Realistic)', color: 'bg-red-500', desc: 'Thích làm việc với máy móc, công cụ, thực tế và hành động. Phù hợp với các ngành: Kỹ sư, Cơ khí, Nông nghiệp, Xây dựng...' },
  'I': { name: 'Nghiên cứu (Investigative)', color: 'bg-orange-500', desc: 'Thích phân tích, quan sát và giải quyết vấn đề bằng tư duy logic. Phù hợp với các ngành: Phân tích dữ liệu, Bác sĩ, Lập trình viên, Nghiên cứu khoa học...' },
  'A': { name: 'Nghệ thuật (Artistic)', color: 'bg-yellow-500', desc: 'Thích sáng tạo, phá vỡ khuôn mẫu và tự do thể hiện bản thân. Phù hợp với các ngành: Thiết kế đồ họa, Kiến trúc, Nhạc sĩ, Content Creator...' },
  'S': { name: 'Xã hội (Social)', color: 'bg-green-500', desc: 'Thích giao tiếp, giúp đỡ, hướng dẫn và chăm sóc người khác. Phù hợp với các ngành: Giáo viên, Tâm lý học, Nhân sự, Y tá...' },
  'E': { name: 'Quản lý (Enterprising)', color: 'bg-blue-500', desc: 'Thích lãnh đạo, thuyết phục, kinh doanh và hướng tới mục tiêu lợi nhuận. Phù hợp với các ngành: Quản trị kinh doanh, Marketing, Luật sư, Sales...' },
  'C': { name: 'Nghiệp vụ (Conventional)', color: 'bg-purple-500', desc: 'Thích làm việc với con số, giấy tờ, có tổ chức và cẩn thận tỉ mỉ. Phù hợp với các ngành: Kế toán, Kiểm toán, Hành chính văn phòng, Logistic...' }
}

const getTypeName = (code) => hollandDict[code]?.name || code
const getTypeColor = (code) => hollandDict[code]?.color || 'bg-gray-500'
const getTypeDesc = (code) => hollandDict[code]?.desc || ''

onMounted(async () => {
  try {
    const data = await $fetch('http://127.0.0.1:8000/api/holland/questions')
    questions.value = data
  } catch (e) {
    alert("Lỗi tải câu hỏi từ Backend!")
  }
})

const submitTest = async () => {
  const token = localStorage.getItem('access_token')
  if (!token) {
    alert("Bạn cần đăng nhập để lưu kết quả!")
    navigateTo('/login')
    return
  }

  const formattedAnswers = Object.keys(answers.value).map(id => ({
    question_id: parseInt(id),
    score: answers.value[id]
  }))

  try {
    const res = await $fetch('http://127.0.0.1:8000/api/holland/submit', {
      method: 'POST',
      headers: { 'Authorization': `Bearer ${token}` },
      body: { answers: formattedAnswers }
    })
    
    resultScores.value = res.scores
    finalCode.value = res.holland_code
    isFinished.value = true

    const storedUser = JSON.parse(localStorage.getItem('user_info') || '{}')
    storedUser.current_holland_code = res.holland_code
    localStorage.setItem('user_info', JSON.stringify(storedUser))

  } catch (e) {
    alert("Lỗi khi nộp bài: " + (e.data?.detail || e.message))
  }
}
</script>

<style scoped>
.animate-fade-in-up {
  animation: fadeInUp 0.6s ease-out forwards;
}
@keyframes fadeInUp {
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
}
/* Xử lý hiển thị xuống dòng cho label */
.whitespace-pre-line {
  white-space: pre-line;
}
</style>