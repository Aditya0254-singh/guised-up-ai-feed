<?php

namespace App\Http\Controllers\Api;

use App\Http\Controllers\Controller;
use App\Http\Resources\PostResource;
use App\Services\SearchService;
use Illuminate\Http\Request;
use Illuminate\Http\Resources\Json\AnonymousResourceCollection;

/**
 * Handles semantic search requests.
 */
class SearchController extends Controller
{
    public function __construct(
        private readonly SearchService $searchService,
    ) {
    }

    /**
     * Search posts by a query string.
     */
    public function index(Request $request): AnonymousResourceCollection
    {
        $request->validate([
            'query' => ['required', 'string', 'min:1', 'max:255'],
        ]);

        $results = $this->searchService->search($request->query('query'));

        return PostResource::collection($results);
    }
}