<template>
    <svg class="fill-none stroke-[1.5px]" viewBox="0 0 24 24">
        <iconSVG/>
    </svg>
</template>

<script setup lang="ts">
import { defineAsyncComponent } from 'vue';

const props = defineProps<{
    name: "AiText" | "CheckCircle" | "ChevronDown" | "Eye" | "Files" | "GitCommit" | "GitPullRequest" | "Information" | "LogOut" | "Settings2" | "SpeechBubble" | "ThumbsUp" | "Trash" | "Users" | "User" | "Sparkles" | "CircleDotted" | "WarningTriangle" | "Share"
}>()

const iconSVG = defineAsyncComponent(() => import(`./${props.name}.vue`));

</script>
