<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
    <div class="text-center mb-16">
      <h1 class="text-4xl font-extrabold text-blue-900 mb-4">Đội ngũ Cố vấn Chuyên gia</h1>
      <p class="text-lg text-gray-600 max-w-2xl mx-auto">
        Đồng hành cùng bạn là những chuyên gia hàng đầu trong lĩnh vực giáo dục, tâm lý học và định hướng nghề nghiệp.
      </p>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 mb-20">
      
      <div class="bg-white rounded-xl shadow-md border border-gray-100 overflow-hidden hover:shadow-xl transition-shadow duration-300">
        <div class="h-48 bg-gray-200 overflow-hidden">
          <img src="https://ui-avatars.com/api/?name=Nguyen+Duc+Nghia&background=0D8ABC&color=fff&size=256" alt="Chuyên gia" class="w-full h-full object-cover object-center" />
        </div>
        <div class="p-6">
          <h3 class="text-xl font-bold text-gray-900 mb-1">TS. Nguyễn Văn A</h3>
          <p class="text-blue-600 font-medium text-sm mb-3">Chuyên gia hướng nghiệp tuyển sinh</p>
          <p class="text-gray-600 text-sm mb-6 line-clamp-3">
            Hơn 40 năm trong ngành giáo dục, chuyên gia hàng đầu trong lĩnh vực tư vấn hướng nghiệp và tuyển sinh. Nguyên Phó Giám đốc ĐHQG TP.HCM.
          </p>
          <NuxtLink to="/appointments/book?consultant=1" class="block w-full text-center bg-blue-50 text-blue-600 font-semibold py-2 rounded-lg hover:bg-blue-600 hover:text-white transition-colors">
            Đặt lịch tư vấn
          </NuxtLink>
        </div>
      </div>

      <div class="bg-white rounded-xl shadow-md border border-gray-100 overflow-hidden hover:shadow-xl transition-shadow duration-300">
        <div class="h-48 bg-gray-200 overflow-hidden">
          <img src="https://ui-avatars.com/api/?name=Minh+Doan&background=0D8ABC&color=fff&size=256" alt="Chuyên gia" class="w-full h-full object-cover object-center" />
        </div>
        <div class="p-6">
          <h3 class="text-xl font-bold text-gray-900 mb-1">ThS. Trần Văn B</h3>
          <p class="text-blue-600 font-medium text-sm mb-3">Chuyên gia Tham vấn tâm lý</p>
          <p class="text-gray-600 text-sm mb-6 line-clamp-3">
            Hơn 25 năm kinh nghiệm làm việc, giúp học sinh khơi dậy tiềm năng và sống trọn vẹn với sứ mệnh của mình.
          </p>
          <NuxtLink to="/appointments/book?consultant=2" class="block w-full text-center bg-blue-50 text-blue-600 font-semibold py-2 rounded-lg hover:bg-blue-600 hover:text-white transition-colors">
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
// Sau này chúng ta sẽ dùng fetch API để lấy danh sách từ Backend FastAPI ở đây
</script>