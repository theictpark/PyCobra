@if (error)
<div class="rounded-xl border border-red-500/40 bg-red-500/10 px-4 py-3 text-sm text-red-300">
    {{ error }}
</div>
@endif

@if (success)
<div class="rounded-xl border border-emerald-500/40 bg-emerald-500/10 px-4 py-3 text-sm text-emerald-300">
    {{ success }}
</div>
@endif
