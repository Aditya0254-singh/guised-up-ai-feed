<?php

namespace App\Http\Resources;

use Illuminate\Http\Request;
use Illuminate\Http\Resources\Json\JsonResource;

/**
 * @mixin \App\Models\Interaction
 */
class InteractionResource extends JsonResource
{
    /**
     * Transform the resource into an array.
     *
     * Deliberately excludes user_id/post_id here — this resource is
     * returned as a confirmation of the interaction just logged, in the
     * context of a request that already identified the user and post.
     *
     * @return array<string, mixed>
     */
    public function toArray(Request $request): array
    {
        return [
            'id' => $this->id,
            'interaction_type' => $this->interaction_type,
            'created_at' => $this->created_at,
        ];
    }
}