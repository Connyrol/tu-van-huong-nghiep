<template>
  <div class="max-w-7xl mx-auto py-16 px-4 sm:px-6 lg:px-8">
    
    <h1 class="text-3xl text-center text-[#1e3a8a] mb-10 tracking-wide font-bold">
      Danh sách Khóa học Kỹ năng
    </h1>

    <div class="flex justify-center mb-12">
      <div class="relative w-full max-w-md">
        <select
          v-model="selectedTarget"
          class="w-full appearance-none bg-white border border-gray-300 text-gray-700 py-3 px-6 rounded-full focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-shadow cursor-pointer"
        >
          <option value="">Lựa chọn khóa học (Tất cả)</option>
          <option value="Dành cho học sinh lớp 10-12">Dành cho học sinh lớp 10-12</option>
          <option value="Dành cho sinh viên">Dành cho sinh viên</option>
        </select>
        <div class="pointer-events-none absolute inset-y-0 right-0 flex items-center px-5 text-gray-500">
          <svg class="fill-current h-4 w-4" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">
            <path d="M9.293 12.95l.707.707L15.657 8l-1.414-1.414L10 10.828 5.757 6.586 4.343 8z" />
          </svg>
        </div>
      </div>
    </div>

    <div v-if="selectedTarget === 'Dành cho sinh viên'" class="mt-8 bg-amber-50 border border-amber-200 rounded-2xl p-12 text-center shadow-sm">
      <div class="text-5xl mb-4">⏳</div>
      <h3 class="text-xl font-bold text-amber-900 mb-2">Hệ thống đang cập nhật</h3>
      <p class="text-amber-700 font-medium">Các khóa học dành cho sinh viên sẽ được cập nhật trong thời gian sắp tới.</p>
    </div>

    <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 mt-8">
      
      <div v-for="(course, index) in highschoolCourses" :key="index" class="bg-white rounded-2xl shadow-sm border border-gray-100 flex flex-col h-full overflow-hidden hover:shadow-lg transition-all duration-300 hover:-translate-y-1">
        <div class="h-48 bg-gray-200 overflow-hidden relative">
          <img :src="course.image" :alt="course.title" class="w-full h-full object-cover" />
          <div class="absolute top-3 left-3 bg-blue-600 text-white text-xs font-bold px-3 py-1 rounded-full shadow">
            Lớp 10-12
          </div>
        </div>
        
        <div class="p-6 flex flex-col flex-1">
          <h3 class="text-xl font-bold text-blue-900 mb-3">{{ course.title }}</h3>
          <p class="text-gray-600 text-sm flex-1 leading-relaxed mb-6 line-clamp-4">
            {{ course.desc }}
          </p>
          
          <button type="button" class="w-full bg-blue-50 text-blue-700 border border-blue-200 font-bold py-3.5 rounded-xl hover:bg-blue-600 hover:text-white transition-colors uppercase tracking-wider text-sm shadow-sm cursor-pointer">
            Vào học
          </button>
        </div>
      </div>

    </div>

  </div>
</template>

<script setup>
import { ref } from 'vue'

const selectedTarget = ref('')

// Dữ liệu 6 khóa học cho khối 10-12
const highschoolCourses = [
  {
    title: "Hướng nghiệp dành cho học sinh",
    desc: "Khóa học kết hợp sử dụng các lý thuyết hướng nghiệp quốc tế cùng với kinh nghiệm thực tiễn trong lĩnh vực giáo dục và tư vấn hướng nghiệp tại Việt Nam. Sau khóa học, học sinh vận dụng kiến thức được học để hiểu bản thân, đưa ra các quyết định đúng đắn để chọn ngành, chọn nghề.",
    image: "https://images.unsplash.com/photo-1523240795612-9a054b0db644?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
  },
  {
    title: "Kỹ năng học nhóm",
    desc: "Bạn có từng đau đầu khi phải gánh team hay phải đi nhắc nhở từng người làm bài? Nếu trả lời có, bạn cần tham gia khóa Kỹ năng học nhóm. Học nhóm khó cũng trở nên dễ dàng nếu bạn nắm được bí kíp.",
    image: "https://images.unsplash.com/photo-1522071820081-009f0129c71c?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
  },
  {
    title: "Kỹ năng tự nhận thức",
    desc: "Tự nhận thức là bạn luôn biết mình là ai, cần làm gì và phải sống thế nào, hiểu được điểm mạnh để phát huy, biết được điểm yếu để khắc phục và giúp mình trở nên một phiên bản tốt hơn ngày hôm qua.",
    image: "https://images.unsplash.com/photo-1507537297725-24a1c029d3ca?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
  },
  {
    title: "Kỹ năng điều chỉnh và quản lý cảm xúc",
    desc: "Quản lý cảm xúc là hiểu rõ cảm xúc của chính mình và người đang giao tiếp với bạn. Quản lý cảm xúc tốt sẽ giúp bạn làm giảm sự căng thẳng, giải quyết các mâu thuẫn hài hòa và mang tính xây dựng hơn. Từ đó, bạn sẽ dễ dàng đưa ra quyết định và giải quyết các vấn đề khó khăn hiệu quả hơn.",
    image: "https://images.unsplash.com/photo-1499209974431-9dddcece7f88?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
  },
  {
    title: "Chiến thuật học nhanh nhớ lâu",
    desc: "Bạn không cần mày mò học thuộc lòng nữa, với chiến thuật học nhanh nhớ lâu bạn sẽ vượt qua các kỳ thi, kiểm tra… bằng cách dễ dàng nhất.",
    image: "https://images.unsplash.com/photo-1456406644174-8ddd4cd52a06?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
  },
  {
    title: "Kỹ năng học tập dưới áp lực",
    desc: "Áp lực là điều không ai tránh khỏi. Bạn áp lực vì bị “chôn vùi” trong một mớ kiến thức hỗn độn khi kì thi sắp đến, gia đình kỳ vọng với xếp hạng loại giỏi... Khóa học giúp bạn đối mặt và có kỹ năng tốt nhất để giải quyết các lo âu.",
    image: "https://images.unsplash.com/photo-1434030216411-0b793f4b4173?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
  }
]
</script>

<style scoped>
/* Giới hạn số dòng hiển thị cho phần mô tả để các thẻ luôn đều nhau */
.line-clamp-4 {
  display: -webkit-box;
  -webkit-line-clamp: 4;
  -webkit-box-orient: vertical;  
  overflow: hidden;
}
</style>