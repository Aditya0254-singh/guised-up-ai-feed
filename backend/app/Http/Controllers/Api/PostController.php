<?php

namespace App\Http\Controllers\Api;

use App\Http\Controllers\Controller;
use App\Http\Requests\CreatePostRequest;
use App\Http\Resources\PostResource;
use App\Services\PostService;
use Illuminate\Http\JsonResponse;

/**
 * Handles post creation.
 */
class PostController extends Controller
{
    public function __construct(
        private readonly PostService $postService,
    ) {
    }

    /**
     * Store a newly created post.
     */
    public function store(CreatePostRequest $request): JsonResponse
    {
        $post = $this->postService->createPost(
            $request->user(),
            $request->validated()
        );

        return (new PostResource($post))
            ->response()
            ->setStatusCode(201);
    }
}