<?php

namespace App\Services;

use App\Models\Interaction;
use App\Models\Post;
use App\Models\User;
use InvalidArgumentException;

/**
 * Handles logging of user interactions with posts.
 */
class InteractionService
{
    /**
     * Record an interaction between a user and a post.
     *
     * @throws InvalidArgumentException if the interaction type is not supported.
     */
    public function recordInteraction(User $user, Post $post, string $interactionType): Interaction
    {
        if (! in_array($interactionType, Interaction::TYPES, true)) {
            throw new InvalidArgumentException(
                "Invalid interaction type [{$interactionType}]. Expected one of: " . implode(', ', Interaction::TYPES)
            );
        }

        $interaction = $user->interactions()->create([
            'post_id' => $post->id,
            'interaction_type' => $interactionType,
        ]);

        // TODO(phase-2): Feed this interaction into a relationship/affinity
        // score between $user and $post's author (or into feed ranking
        // signals more generally). Left as a TODO because scoring logic and
        // its storage (e.g. a materialized score table or on-the-fly
        // aggregation) belong to the feed-ranking phase, not interaction
        // logging itself.

        return $interaction;
    }
}