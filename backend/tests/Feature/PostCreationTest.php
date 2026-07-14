<?php

namespace Tests\Feature;

use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Tests\TestCase;

class PostCreationTest extends TestCase
{
    use RefreshDatabase;

    public function test_an_authenticated_user_can_create_a_post(): void
    {
        $user = User::factory()->create();

        $response = $this->actingAs($user, 'sanctum')
            ->postJson('/api/posts', [
                'content' => 'Spent the evening reading Atomic Habits.',
            ]);

        $response->assertStatus(201)
            ->assertJsonPath('data.content', 'Spent the evening reading Atomic Habits.');

        $this->assertDatabaseHas('posts', [
            'user_id' => $user->id,
            'content' => 'Spent the evening reading Atomic Habits.',
        ]);
    }

    public function test_an_unauthenticated_user_cannot_create_a_post(): void
    {
        $response = $this->postJson('/api/posts', [
            'content' => 'This should not be allowed.',
        ]);

        $response->assertStatus(401);

        $this->assertDatabaseMissing('posts', [
            'content' => 'This should not be allowed.',
        ]);
    }

    public function test_post_creation_requires_content(): void
    {
        $user = User::factory()->create();

        $response = $this->actingAs($user, 'sanctum')
            ->postJson('/api/posts', []);

        $response->assertStatus(422)
            ->assertJsonValidationErrors(['content']);
    }
}