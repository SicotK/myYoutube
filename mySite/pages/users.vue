<template>
    <div>
        <h2>List of users</h2>
        <br />
        <div v-for="user in users.data">
            <NuxtLink :to="`/user/${user.id}`">{{ user.username }}</NuxtLink>
        </div>
    </div>
</template>

<script setup>
    // fetch the users
    const { data: users, error } = await useFetch('http://127.0.0.1:5000/users', {
        params: { "pseudo": "Test", "page": 1, "perPage": 10 },
        headers: {'Content-Type': 'application/json'},
        method: 'GET'
    })
    console.log(users.value)
    console.log(error)

// {
//     "pseudo": "Test",
//     "page": 1,
//     "perPage": 1
// }

    // {
    //     "message": "OK",
    //     "data": [
    //         {
    //             "id": 1,
    //             "username": "test1",
    //             "email": "test1@gmail.com",
    //             "pseudo": "Test 1",
    //             "created_at": "2023-09-26T14:36:01"
    //         }
    //     ],
    //     "pager": {
    //         "current": 1,
    //         "total": 1
    //     }
    // }
</script>