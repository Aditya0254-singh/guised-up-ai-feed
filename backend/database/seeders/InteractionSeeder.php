<?php

namespace Database\Seeders;

use App\Models\Interaction;
use App\Models\Post;
use App\Models\User;
use Illuminate\Database\Seeder;

class InteractionSeeder extends Seeder
{
    /**
     * Seed a random spread of interactions across users and posts so that
     * future feed-ranking work has realistic signal data to compute against.
     */
    public function run(): void
    {
        $users = User::all();
        $posts = Post::all();

        foreach ($posts as $post) {
            // Each post gets a handful of random interactions from random
            // users, with VIEW weighted more heavily than REACTION/REPLY —
            // mirroring realistic usage where views vastly outnumber
            // active engagement.
            $interactionCount = fake()->numberBetween(1, 6);

            for ($i = 0; $i < $interactionCount; $i++) {
                Interaction::factory()->create([
                    'user_id' => $users->random()->id,
                    'post_id' => $post->id,
                    'interaction_type' => fake()->randomElement([
                        Interaction::TYPE_VIEW,
                        Interaction::TYPE_VIEW,
                        Interaction::TYPE_VIEW,
                        Interaction::TYPE_REACTION,
                        Interaction::TYPE_REACTION,
                        Interaction::TYPE_REPLY,
                    ]),
                ]);
            }
        }
    }
}