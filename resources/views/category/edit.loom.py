<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Edit Category — PyCobra</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>

<body class="min-h-screen bg-zinc-950 text-zinc-100 p-8">
    <main class="max-w-2xl mx-auto">
        <div class="mb-6 flex items-center justify-between">
            <h1 class="text-3xl font-bold text-amber-300">Edit Category</h1>
            <a href="/categories" data-q-link class="text-sm text-zinc-400 hover:text-white">&larr; Back to List</a>
        </div>

        <form method="POST" action="/categories/edit/{{ category.id }}" data-q-form
            class="space-y-5 rounded-xl border border-zinc-800 bg-zinc-900/60 p-6">
            @if (errors)
            <div class="mb-5 rounded-xl border border-red-500/40 bg-red-500/10 p-4 text-sm text-red-300">
                {{ errors }}
            </div>
            @endif
            <div>
                <label class="block text-sm font-medium text-zinc-300 mb-1">Name *</label>
                <input type="text" name="name" value="{{ category.name }}" required
                    class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
            </div>

            <div>
                <label class="block text-sm font-medium text-zinc-300 mb-1">Slug *</label>
                <input type="text" name="slug" value="{{ category.slug }}" required
                    class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
            </div>

            <div>
                <label class="block text-sm font-medium text-zinc-300 mb-1">Description</label>
                <textarea name="description" rows="3"
                    class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">{{ category.description }}</textarea>
            </div>

            <div class="grid grid-cols-2 gap-4">
                <div>
                    <label class="block text-sm font-medium text-zinc-300 mb-1">Sort Order</label>
                    <input type="number" name="sort_order" value="{{ category.sort_order }}" min="0"
                        class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
                </div>
                <div>
                    <label class="block text-sm font-medium text-zinc-300 mb-1">Discount Rate (%)</label>
                    <input type="number" step="0.01" name="discount_rate" value="{{ category.discount_rate }}" min="0" max="100"
                        class="w-full rounded-lg border border-zinc-700 bg-zinc-950 px-3.5 py-2 text-sm text-white focus:border-amber-400 focus:outline-none">
                </div>
            </div>

            <div class="flex items-center gap-2">
                <input type="checkbox" id="is_active" name="is_active" value="1" {{ checked_attr }}
                    class="h-4 w-4 rounded border-zinc-700 bg-zinc-950 text-amber-400">
                <label for="is_active" class="text-sm text-zinc-300">Active</label>
            </div>

            <button type="submit"
                class="w-full rounded-lg bg-amber-400 px-4 py-2.5 text-sm font-semibold text-zinc-950 hover:bg-amber-300 transition">
                Update Category
            </button>
        </form>
    </main>
</body>

</html>
