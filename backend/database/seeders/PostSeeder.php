<?php

namespace Database\Seeders;

use App\Models\Post;
use App\Models\User;
use Illuminate\Database\Seeder;

class PostSeeder extends Seeder
{
    /**
     * Seed 15 demo posts, distributed across the seeded users.
     */
    public function run(): void
    {
        $users = User::all();

        Post::factory()
            ->count(15)
            ->make()
            ->each(function (Post $post) use ($users) {
                $post->user_id = $users->random()->id;
                $post->save();
            });
    }
}