<?php

namespace App\Http\Controllers\Api;

use App\Http\Controllers\Controller;
use App\Http\Requests\InteractionRequest;
use App\Http\Resources\InteractionResource;
use App\Models\Post;
use App\Services\InteractionService;
use Illuminate\Http\JsonResponse;

/**
 * Handles logging of user interactions with posts.
 */
class InteractionController extends Controller
{
    public function __construct(
        private readonly InteractionService $interactionService,
    ) {
    }

    /**
     * Store a newly recorded interaction.
     */
    public function store(InteractionRequest $request): JsonResponse
    {
        $post = Post::findOrFail($request->validated('post_id'));

        $interaction = $this->interactionService->recordInteraction(
            $request->user(),
            $post,
            $request->validated('interaction_type')
        );

        return (new InteractionResource($interaction))
            ->response()
            ->setStatusCode(201);
    }
}