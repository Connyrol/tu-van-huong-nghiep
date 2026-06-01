<template>
  <div class="py-20 text-center">
    <h1 class="text-5xl font-extrabold text-blue-900 mb-6 tracking-tight">
      Khởi Tạo Tương Lai Cùng <span class="text-blue-600">CareerGuide</span>
    </h1>
    
    <p class="text-xl text-gray-600 mb-10 max-w-2xl mx-auto leading-relaxed">
      Khám phá tiềm năng bản thân qua bài trắc nghiệm Holland, trò chuyện cùng AI và kết nối trực tiếp với các chuyên gia tư vấn hàng đầu để vững bước trên con đường sự nghiệp.
    </p>
    <div class="flex flex-col sm:flex-row justify-center items-center gap-4">
      <NuxtLink to="/holland-test" class="bg-blue-600 text-white font-bold px-8 py-3 rounded-full shadow-lg hover:bg-blue-700 hover:shadow-xl transform hover:-translate-y-1 transition-all">
        Làm Trắc Nghiệm Holland
      </NuxtLink>
      <NuxtLink to="/consultants" class="bg-white text-blue-600 border-2 border-blue-600 font-bold px-8 py-3 rounded-full shadow hover:bg-blue-50 transform hover:-translate-y-1 transition-all">
        Gặp Gỡ Chuyên Gia
      </NuxtLink>
    </div>
  </div>
</template>