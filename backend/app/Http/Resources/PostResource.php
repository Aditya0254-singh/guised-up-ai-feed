<?php

namespace App\Http\Resources;

use Illuminate\Http\Request;
use Illuminate\Http\Resources\Json\JsonResource;

/**
 * @mixin \App\Models\Post
 */
class PostResource extends JsonResource
{
    /**
     * Transform the resource into an array.
     *
     * @return array<string, mixed>
     */
    public function toArray(Request $request): array
    {
        return [
            'id' => $this->id,
            'content' => $this->content,
            'image_url' => $this->image_url,
            'created_at' => $this->created_at,
            'author' => new UserResource($this->whenLoaded('user')),

            // TODO(phase-2): Replace with a real aggregate once interaction
            // counting strategy is decided (live COUNT query vs. a cached
            // counter column vs. counts computed during feed ranking).
            // Returning 0 as a placeholder rather than omitting the key so
            // the API contract/shape is stable for frontend consumption now.
            'interaction_count' => $this->whenLoaded('interactions', fn () => $this->interactions->count(), 0),
        ];
    }
}