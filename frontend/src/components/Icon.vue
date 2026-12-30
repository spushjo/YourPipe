<script setup lang="ts">
defineProps<{ name: keyof typeof icons; size?: number }>()
</script>
<script lang="ts">
const icons = {
  open: '<circle cx="12" cy="12" r="7"/>', lock: '<rect x="5" y="10.5" width="14" height="9.5" rx="2.5"/><path d="M8.5 10.500V7.500a3.500 3.500 0 0 1 7 0v3"/>',
  guess: '<circle cx="12" cy="12" r="8" stroke-dasharray="3.6 2.7"/>', warn: '<path d="M12 4.500L21 19.500H3zM12 10v4.500M12 17h.010"/>',
  choose: '<rect x="4" y="4" width="11" height="11" rx="2.500"/><path d="M18 9h.500A1.500 1.500 0 0 1 20 10.500v8a1.500 1.500 0 0 1-1.500 1.500h-8A1.500 1.500 0 0 1 9 18.500V18"/>',
  pencil: '<path d="M5 19l1-4L15.500 5.500a2.100 2.100 0 0 1 3 3L9 18zM13.500 7.500l3 3"/>', ask: '<circle cx="12" cy="12" r="8.500"/><path d="M9.700 9.700a2.400 2.400 0 1 1 3.500 2.200c-.8.4-1.200.9-1.200 1.800M12 16.500h.010"/>',
  note: '<circle cx="12" cy="12" r="8.500"/><path d="M12 11v5.500M12 7.700h.010"/>', bad: '<circle cx="12" cy="12" r="8.500"/><path d="M9 9l6 6M15 9l-6 6"/>', alarm: '<circle cx="12" cy="12" r="8.500"/><path d="M12 7.500v5.500M12 16.300h.010"/>',
  check: '<path d="M5.500 12.500l4 4 9-9"/>', cross: '<path d="M6 6l12 12M18 6L6 18"/>', left: '<path d="M14.500 6l-6 6 6 6"/>', right: '<path d="M9.500 6l6 6-6 6"/>', up: '<path d="M6 14.500l6-6 6 6"/>', down: '<path d="M6 9.500l6 6 6-6"/>',
  month: '<rect x="4" y="5.500" width="16" height="14.500" rx="3"/><path d="M4 10.500h16M8.500 3.500v4M15.500 3.500v4"/>', file: '<path d="M6 6.500A2.500 2.500 0 0 1 8.500 4H14l4.500 4.500v9A2.500 2.500 0 0 1 16 20H8.500A2.500 2.500 0 0 1 6 17.500zM14 4v4.500h4.500M9.500 13h5M9.500 16.500h3"/>',
  sent: '<path d="M20 4L10.500 13.500M20 4l-6 16-3.500-6.500L4 10z"/>', clock: '<circle cx="12" cy="12" r="8.500"/><path d="M12 7.500V12l3 2"/>', back: '<path d="M8 5L4 9l4 4M4 9h10a5.500 5.500 0 0 1 0 11h-3"/>',
  upload: '<path d="M12 16V5M7.500 9L12 4.500 16.500 9M5 15.500v2A2.500 2.500 0 0 0 7.500 20h9a2.500 2.500 0 0 0 2.500-2.500v-2"/>', download: '<path d="M12 4.500V15M7.500 11l4.500 4.500 4.500-4.500M5 19.500h14"/>', swap: '<path d="M5 9h13M15 6l3 3-3 3M19 15H6M9 12l-3 3 3 3"/>',
}
</script>
<template><svg :width="size ?? 24" :height="size ?? 24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" v-html="icons[name]" /></template>
