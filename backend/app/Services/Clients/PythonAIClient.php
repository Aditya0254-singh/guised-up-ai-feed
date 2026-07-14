<?php

namespace App\Services\Clients;

use App\Models\Post;
use App\Models\User;
use Illuminate\Http\Client\PendingRequest;
use Illuminate\Support\Facades\Http;
use Illuminate\Support\Collection;

/**
 * Thin HTTP wrapper around the external Python FastAPI AI service.
 *
 * Responsible ONLY for transport (request/response plumbing). Business
 * logic (what to do with the response, when to call this client, how to
 * merge results with Eloquent data) lives in the Services layer, not here.
 */
class PythonAIClient
{
    /**
     * Build a pre-configured HTTP client pointed at the Python AI service.
     */
    private function client(): PendingRequest
    {
        return Http::baseUrl(config('services.python_ai.url'))
            ->acceptJson()
            ->timeout(10);
    }

    /**
     * Request embedding generation for a post's content.
     *
     * TODO(phase-2): Implement the actual HTTP call. Expected contract:
     *   POST {python_ai.url}/embeddings
     *   Request body:  { "post_id": int, "content": string }
     *   Response body: { "vector": float[], "model_name": string }
     * The response should then be persisted via the Embedding model by
     * whichever service/job calls this method (likely PostService or a
     * queued job), not by this client itself.
     */
    public function generateEmbedding(Post $post): void
    {
        // TODO(phase-2): $this->client()->post('/embeddings', [
        //     'post_id' => $post->id,
        //     'content' => $post->content,
        // ]);
    }

    /**
     * Request a semantic search against stored embeddings.
     *
     * TODO(phase-2): Implement the actual HTTP call. Expected contract:
     *   POST {python_ai.url}/search
     *   Request body:  { "query": string, "limit"?: int }
     *   Response body: { "results": [ { "post_id": int, "score": float } ] }
     * The response is expected to be mapped into SearchResultDTO instances
     * by SearchService before being merged with Eloquent Post data.
     */
    public function semanticSearch(string $query): Collection
    {
        // TODO(phase-2): $response = $this->client()->post('/search', ['query' => $query]);
        return collect();
    }

    /**
     * Request feed ranking scores for a candidate set of posts.
     *
     * TODO(phase-2): Implement the actual HTTP call. Expected contract:
     *   POST {python_ai.url}/rank
     *   Request body:  { "user_id": int, "post_ids": int[] }
     *   Response body: { "scores": [ { "post_id": int, "score": float } ] }
     * The response is expected to be mapped into FeedScoreDTO instances by
     * FeedService, which will then sort/merge them with the candidate
     * Post collection.
     *
     * @param  Collection<int, Post>  $candidates
     */
    public function rankFeed(User $user, Collection $candidates): Collection
    {
        // TODO(phase-2): $response = $this->client()->post('/rank', [
        //     'user_id' => $user->id,
        //     'post_ids' => $candidates->pluck('id')->all(),
        // ]);
        return collect();
    }
}