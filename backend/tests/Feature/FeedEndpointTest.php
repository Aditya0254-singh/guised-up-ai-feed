<?php

namespace Tests\Feature;

use App\Models\Post;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Tests\TestCase;

class FeedEndpointTest extends TestCase
{
    use RefreshDatabase;

    public function test_an_authenticated_user_can_view_the_feed(): void
    {
        $user = User::factory()->create();
        Post::factory()->count(5)->create();

        $response = $this->actingAs($user, 'sanctum')
            ->getJson('/api/feed');

        $response->assertStatus(200)
            ->assertJsonStructure([
                'data' => [
                    ['id', 'content', 'image_url', 'created_at', 'author', 'interaction_count'],
                ],
            ]);
    }

    public function test_the_feed_returns_posts_in_reverse_chronological_order(): void
    {
        $user = User::factory()->create();

        $older = Post::factory()->create(['created_at' => now()->subDays(2)]);
        $newer = Post::factory()->create(['created_at' => now()]);

        $response = $this->actingAs($user, 'sanctum')
            ->getJson('/api/feed');

        $response->assertStatus(200);
        $ids = collect($response->json('data'))->pluck('id');

        $this->assertSame($newer->id, $ids->first());
        $this->assertSame($older->id, $ids->last());
    }

    public function test_an_unauthenticated_user_cannot_view_the_feed(): void
    {
        $response = $this->getJson('/api/feed');

        $response->assertStatus(401);
    }
}