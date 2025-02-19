<template>
  <FullPage>
  <template #header>
    <div class="flex w-full h-full items-center gap-[24px] justify-between">
      <div class="flex gap-3">
        <router-link to="onboarding">
          <p class="text-sm text-white">Work</p>
        </router-link>
        <div class="w-[1px] h-4 bg-[#2B2C33]"/>
        <router-link to="details">
          <p class="text-sm text-[#C0C0C0]">Powered by Gun.io</p>
        </router-link>
      </div>
      <div class="flex gap-3">
        <button @click="settingsEnabled = true" class="flex justify-center items-center size-8 bg-[#222329] border border-[#131417] cursor-pointer">
          <div class="size-3 bg-[#C0C0C0]"/>
        </button>
      </div>
    </div>
  </template>
  <template #content>
    <div class="flex flex-col gap-[48px]">
      <icon name="GitPullRequest" class="size-8 stroke-sentiment-success"/>
      <img :src="GithubLogo" class="size-8"/>
      <img :src="GunLogo" class="size-8"/>
      <div class="w-full h-[200px] bg-neutral-30 border border-neutral-10"/>
      <div class="w-full h-[200px] bg-amber-900"/>
      <div class="w-full h-[200px] bg-amber-900"/>
      <div class="w-full h-[200px] bg-amber-900"/>
    </div>
  </template>
  <template #footer>
    <div class="flex w-full h-full items-center justify-center">
      <p class="text-xs text-[#8E8E91] tracking-test">Have any problem? Contact us at support@gun.io</p>
    </div>
  </template>
  <template v-if="settingsEnabled" #overlay>
    <div @click="settingsEnabled = false" class="w-[640px] h-[640px] bg-amber-100">

    </div>
  </template>
</FullPage>
</template>

<script setup lang="ts">
import { RouterLink } from 'vue-router';
import { ref } from 'vue'

import FullPage from '@/components/pages/FullPage.vue'
import Icon from '@/components/icons/Icon.vue';

import GunLogo from '@/assets/logos/gun-logo.svg'
import GithubLogo from '@/assets/logos/github-logo.svg'

const settingsEnabled = ref(false)

</script>
