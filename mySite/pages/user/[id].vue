<template>
    <div>
        <h2>Detail of the user (id = {{ id }})</h2>
        <p>Bonjour tout le monde, voici un paragraphe de test ^^</p>
    </div>
</template>

<script setup>
    const { id } = useRoute().params
    // const UI = requête myApi
    // const data = useFetch...
</script>