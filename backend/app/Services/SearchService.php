<?php

namespace App\Services;

use App\Services\Clients\PythonAIClient;
use Illuminate\Support\Collection;

/**
 * Handles semantic search requests against posts.
 */
class SearchService
{
    public function __construct(
        private readonly PythonAIClient $pythonAIClient,
    ) {
    }

    /**
     * Perform a semantic search for the given query string.
     *
     * TODO(phase-2): This should call PythonAIClient::semanticSearch() to
     * obtain a ranked list of matching post IDs (likely as SearchResultDTO
     * instances), then hydrate those into full Post models (with embedding
     * and user relationships loaded) before returning. Left unimplemented
     * because vector search and result-scoring logic belong to a later
     * phase once the FastAPI service and pgvector query strategy are final.
     *
     * @return Collection<int, mixed>
     */
    public function search(string $query): Collection
    {
        // TODO(phase-2): $results = $this->pythonAIClient->semanticSearch($query);
        return collect();
    }
}