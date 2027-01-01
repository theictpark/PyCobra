<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ category.name }} — Category Details</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>

<body class="min-h-screen bg-zinc-950 text-zinc-100 p-8">
    <main class="max-w-2xl mx-auto">
        <div class="mb-6 flex items-center justify-between">
            <h1 class="text-3xl font-bold text-amber-300">{{ category.name }}</h1>
            <a href="/categories" data-q-link class="text-sm text-zinc-400 hover:text-white">&larr; Back to List</a>
        </div>

        <div class="rounded-xl border border-zinc-800 bg-zinc-900/60 p-6 space-y-4 text-sm">
            <div class="flex justify-between border-b border-zinc-800 pb-3">
                <span class="text-zinc-400">ID</span>
                <span class="font-mono text-zinc-200">{{ category.id }}</span>
            </div>
            <div class="flex justify-between border-b border-zinc-800 pb-3">
                <span class="text-zinc-400">Slug</span>
                <span class="text-zinc-200">{{ category.slug }}</span>
            </div>
            <div class="flex justify-between border-b border-zinc-800 pb-3">
                <span class="text-zinc-400">Sort Order</span>
                <span class="text-zinc-200">{{ category.sort_order }}</span>
            </div>
            <div class="flex justify-between border-b border-zinc-800 pb-3">
                <span class="text-zinc-400">Discount Rate</span>
                <span class="text-zinc-200">{{ category.discount_rate }}%</span>
            </div>
            <div class="flex justify-between border-b border-zinc-800 pb-3">
                <span class="text-zinc-400">Status</span>
                <span class="text-amber-300">{{ "Active" if category.is_active else "Inactive" }}</span>
            </div>
            <div>
                <span class="block text-zinc-400 mb-1">Description</span>
                <p class="text-zinc-200">{{ category.description }}</p>
            </div>
        </div>

        <div class="mt-6 flex items-center gap-3">
            <a href="/categories/edit/{{ category.id }}" data-q-link
                class="rounded-lg bg-amber-400 px-4 py-2 text-sm font-semibold text-zinc-950 hover:bg-amber-300 transition">
                Edit Category
            </a>
            <form method="POST" action="/categories/delete/{{ category.id }}" data-q-form>
                <button type="submit"
                    class="rounded-lg border border-red-500/40 bg-red-500/10 px-4 py-2 text-sm font-semibold text-red-300 hover:bg-red-500/20 transition">
                    Delete
                </button>
            </form>
        </div>
    </main>
</body>

</html>
