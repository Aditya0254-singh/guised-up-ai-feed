<?php

namespace App\Services;

use App\Models\Post;
use App\Models\User;
use App\Services\Clients\PythonAIClient;
use Illuminate\Database\Eloquent\Collection;

/**
 * Prepares and (eventually) ranks the personalized feed for a user.
 */
class FeedService
{
    public function __construct(
        private readonly PythonAIClient $pythonAIClient,
    ) {
    }

    /**
     * Get the feed for a given user.
     *
     * TODO(phase-2): Once rankFeed() is implemented, this method should:
     *   1. Load a candidate pool of posts (with embedding + interaction
     *      relationships eager-loaded via Post::scopeWithEmbedding()).
     *   2. Pass that candidate pool to rankFeed() for scoring/ordering.
     *   3. Return the ranked, paginated result.
     * For now it returns posts in simple reverse-chronological order so the
     * endpoint is functional end-to-end while ranking is still unbuilt.
     *
     * @return Collection<int, Post>
     */
    public function getFeed(User $user): Collection
    {
        return Post::query()
            ->withEmbedding()
            ->latestFirst()
            ->get();

        // TODO(phase-2): Replace the line above with:
        // $candidates = Post::query()->withEmbedding()->latestFirst()->get();
        // return $this->rankFeed($user, $candidates);
    }

    /**
     * Rank a candidate set of posts for a given user.
     *
     * TODO(phase-2): This will call PythonAIClient::rankFeed() to obtain
     * per-post relevance/ranking scores (likely returned as FeedScoreDTO
     * instances), then sort $candidates accordingly before returning them.
     * Left unimplemented because feed ranking logic and the FastAPI contract
     * belong to a later phase.
     *
     * @param  Collection<int, Post>  $candidates
     * @return Collection<int, Post>
     */
    public function rankFeed(User $user, Collection $candidates): Collection
    {
        // TODO(phase-2): $scores = $this->pythonAIClient->rankFeed($user, $candidates);
        return $candidates;
    }
}