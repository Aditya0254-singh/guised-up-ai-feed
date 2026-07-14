<?php

namespace App\Http\Controllers\Api;

use App\Http\Controllers\Controller;
use App\Http\Resources\PostResource;
use App\Services\FeedService;
use Illuminate\Http\Request;
use Illuminate\Http\Resources\Json\AnonymousResourceCollection;

/**
 * Handles the personalized feed endpoint.
 */
class FeedController extends Controller
{
    public function __construct(
        private readonly FeedService $feedService,
    ) {
    }

    /**
     * Display the authenticated user's feed.
     */
    public function index(Request $request): AnonymousResourceCollection
    {
        $posts = $this->feedService->getFeed($request->user());

        return PostResource::collection($posts);
    }
}