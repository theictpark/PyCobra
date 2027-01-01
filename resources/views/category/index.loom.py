<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Categories — PyCobra</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>

<body class="min-h-screen bg-zinc-950 text-zinc-100 p-8">
    @code {
        total_categories = len(categories)
    }
    <main class="max-w-5xl mx-auto">
        <div class="flex items-center justify-between mb-8">
            <div>
                <h1 class="text-3xl font-bold text-amber-300">Categories ({{ total_categories }})</h1>
                <p class="text-zinc-400 text-sm mt-1">Manage all product categories</p>
            </div>
            <a href="/categories/create" data-q-link
                class="rounded-lg bg-amber-400 px-4 py-2 text-sm font-semibold text-zinc-950 hover:bg-amber-300 transition">
                + New Category
            </a>
        </div>

        <div class="overflow-hidden rounded-xl border border-zinc-800 bg-zinc-900/60">
            <table class="w-full text-left text-sm">
                <thead class="border-b border-zinc-800 bg-zinc-900 text-zinc-400 uppercase text-xs">
                    <tr>
                        <th class="px-5 py-3">Name</th>
                        <th class="px-5 py-3">Slug</th>
                        <th class="px-5 py-3">Order</th>
                        <th class="px-5 py-3">Status</th>
                        <th class="px-5 py-3 text-right">Actions</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-zinc-800">
                    @foreach (category in categories)
                    <tr class="hover:bg-zinc-900/80">
                        <td class="px-5 py-3 font-medium text-white">{{ category.name }}</td>
                        <td class="px-5 py-3 text-zinc-400">{{ category.slug }}</td>
                        <td class="px-5 py-3 text-zinc-300">{{ category.sort_order }}</td>
                        <td class="px-5 py-3">
                            <span class="rounded-full bg-amber-500/10 px-2.5 py-0.5 text-xs text-amber-300">
                                @if (category.is_active)
                                    Active
                                @else
                                    Inactive
                                @endif
                            </span>
                        </td>
                        <td class="px-5 py-3 text-right space-x-3">
                            <a href="/categories/details/{{ category.id }}" data-q-link class="text-amber-300 hover:underline">Details</a>
                            <a href="/categories/edit/{{ category.id }}" data-q-link class="text-zinc-300 hover:underline">Edit</a>
                        </td>
                    </tr>
                    @endforeach
                </tbody>
            </table>
        </div>
    </main>
</body>

</html>
