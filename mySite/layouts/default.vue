<template>
    <div>
        <header>
            <nav>
                <li><NuxtLink to="/">myYoutube</NuxtLink></li>
                <ul>
                    <li><NuxtLink to="/">Home</NuxtLink></li>
                    <li><NuxtLink to="/user">Profile</NuxtLink></li>
                    <li><NuxtLink to="/user/video">Video</NuxtLink></li>
                </ul>
            </nav>
        </header>

        <!-- Output the page content -->
        <div>
            <slot />
        </div>
    </div>
</template>

<style scoped>
    .router-link-exact-active {
        color: green;
    }
</style>