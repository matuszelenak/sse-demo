<script lang="ts">
    import {SSE} from "sse.js";

    let sse: SSE | null = null;
    let messages: { id: number, message: string }[] = $state([])
    let serverUrl = $state('http://localhost:8000/sse')

    $effect(() => {
        sse = new SSE(serverUrl, {
            headers: {'Content-Type': 'text/plain'},
            payload: 'Hello, world!',
            method: 'POST'
        });

        sse.addEventListener('message', function (e) {
            var payload = JSON.parse(e.data);
            console.log(payload);

            messages.push(payload);
        });

        return () => {
            if (sse) {
                sse.close()
                messages = []
            }
        };
    });

</script>

<h3>Server address</h3>
<input class="input" bind:value={serverUrl}>
<ul>
    {#each messages as message}
        <li>
            {message.id} {message.message}
        </li>
    {/each}
</ul>
