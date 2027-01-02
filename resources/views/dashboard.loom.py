@extends('layout.app')

@section('title')Dashboard — Zephyr@endsection

@section('nav')
@include('components.auth_nav')
@endsection

@section('content')
<div class="rounded-xl border border-zinc-800 bg-zinc-900/60 p-6">
    <h1 class="text-2xl font-bold text-white">Welcome back, {{ user.name }}!</h1>
    <p class="text-zinc-400 text-sm mt-1">You are logged in as <span class="text-amber-300">{{ user.email }}</span>.</p>
    <div class="mt-4 flex items-center gap-2 text-xs">
        <span class="rounded-full bg-amber-500/10 px-2.5 py-1 text-amber-300">
            @if (user.is_admin) Admin @else User @endif
        </span>
        <span class="rounded-full bg-emerald-500/10 px-2.5 py-1 text-emerald-300">
            @if (user.is_active) Active @else Inactive @endif
        </span>
    </div>
</div>
@endsection