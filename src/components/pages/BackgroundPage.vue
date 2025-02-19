<template>
    <section class="relative flex flex-col w-screen h-dvh overflow-hidden bg-[#1E1F24]">
      <header class="w-full h-[100px] px-[5%] lg:px-[25%] z-10">
        <slot name="header"/>
      </header>

      <main class="w-full flex-grow px-[5%] py-[5%] lg:px-[25%] lg:py-[3%] overflow-auto z-10">
        <slot name="content"/>
      </main>

      <div v-if="$slots.stripe" class="absolute inset-x-0 top-0 h-[25%] z-0 opacity-15">
        <div class="bg-gradient-to-b from-[#1E1F24]/0 via-[#1E1F24]/70 to-[#1E1F24] absolute inset-0"/>
        <slot name="stripe"/>
      </div>
    </section>
</template>
