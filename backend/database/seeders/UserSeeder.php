<?php

namespace Database\Seeders;

use App\Models\User;
use Illuminate\Database\Seeder;

class UserSeeder extends Seeder
{
    /**
     * Seed 2 demo users for local development and future feed-ranking testing.
     */
    public function run(): void
    {
        User::factory()->create([
            'name' => 'Ava Thompson',
            'email' => 'ava@example.com',
        ]);

        User::factory()->create([
            'name' => 'Noah Rodriguez',
            'email' => 'noah@example.com',
        ]);
    }
}