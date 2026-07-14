<?php

namespace App\Services;

use App\Models\Post;
use App\Models\User;
use App\Services\Clients\PythonAIClient;

/**
 * Handles business logic for creating and managing posts.
 */
class PostService
{
    public function __construct(
        private readonly PythonAIClient $pythonAIClient,
    ) {
    }

    /**
     * Create a new post for the given user.
     *
     * @param  array{content: string, image_url?: string|null}  $data
     */
    public function createPost(User $user, array $data): Post
    {
        $post = $user->posts()->create([
            'content' => $data['content'],
            'image_url' => $data['image_url'] ?? null,
        ]);

        // TODO(phase-2): Dispatch embedding generation for this post.
        // This will likely be queued (e.g. GenerateEmbeddingJob) rather than
        // called synchronously here, so post creation isn't blocked on the
        // Python service's response time. Left as a TODO because the
        // queueing/job infrastructure and the AI service contract are both
        // out of scope for this phase.
        // $this->pythonAIClient->generateEmbedding($post);

        return $post;
    }
}