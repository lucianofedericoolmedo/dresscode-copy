<template>
    <section class="relative flex flex-col w-screen h-dvh overflow-hidden bg-[#1E1F24]">
      <header class="flex justify-center w-full h-[70px] px-[5%] lg:px-[15%] border-b border-[0.5px] border-[#131417]">
        <div class="w-full max-w-[1100px] h-full">
          <slot name="header"/>
        </div>
      </header>

      <main class="flex justify-center w-full h-full px-[5%] py-[5%] lg:px-[15%] lg:py-[3%] overflow-auto">
        <div class="w-full max-w-[1100px] h-full">
          <slot name="content"/>
        </div>
      </main>

      <footer v-if="$slots.footer" class="flex justify-center w-full h-[70px] px-[5%] lg:px-[15%] border-t border-[0.5px] border-[#131417]">
        <div class="w-full max-w-[1100px] h-full">
          <slot name="footer"/>
        </div>
      </footer>

      <div v-if="$slots.overlay" class="absolute inset-0 flex justify-center items-center bg-black/80 z-40">
        <slot name="overlay"/>
      </div>
    </section>
</template>
