<template>
    <section class="relative flex w-screen h-dvh overflow-hidden bg-[#1E1F24]">
        <div class="relative w-full h-full overflow-y-scroll">
            <div class="w-full h-[15%] bg-[#1E1F24] sticky top-0">
                <div class="w-full h-1/2 px-[5%] border-b border-[#131417]">
                    <slot name="navbar"/>
                </div>
                <div class="w-full h-1/2 px-[5%] border-b border-[#131417]">
                    <slot name="tabs"/>
                </div>
            </div>
            <div class="w-full px-[5%] py-[5%] lg:py-[3%]">
                <slot name="content"/>
            </div>
        </div>
        <div class="hidden lg:flex w-[35%] max-w-[450px] h-full border-l border-[#131417]">
            <slot name="sidebar"/>
        </div>
        <div v-if="modelValue" class="absolute lg:hidden bg-[#1E1F24] inset-0 flex w-full h-full z-40" @click="toggleMobileSideBar">
            <slot name="sidebar"/>
        </div>
        <div v-if="$slots.overlay" class="absolute inset-0 flex justify-center items-center bg-black/80 z-40">
            <slot name="overlay"/>
        </div>
        <div @click="toggleMobileSideBar" class="flex lg:hidden size-12 bg-[#1E1F24] border border-[#131417] shadow-[0px_0px_0px_1px_var(--shadowL1,rgba(165,165,165,0.04)),_-9px_9px_9px_-0.5px_var(--shadowL3,rgba(0,0,0,0.08)),_-18px_18px_18px_-1.5px_var(--shadowL3,rgba(0,0,0,0.08)),_-37px_37px_37px_-3px_var(--shadowL4,rgba(0,0,0,0.16)),_-75px_75px_75px_-6px_var(--shadowL5,rgba(0,0,0,0.24)),_-150px_150px_150px_-12px_var(--ShadowL2,rgba(0,0,0,0.04))] absolute right-10 bottom-10 z-10">
            <slot name="overlay-trigger"/>
        </div>
    </section>
</template>

<script setup lang="ts">

const props = defineProps<{
  modelValue: boolean
}>()

const emit = defineEmits([ "update:modelValue" ])

const toggleMobileSideBar = () => {
    emit("update:modelValue", !props.modelValue)
}

</script>
