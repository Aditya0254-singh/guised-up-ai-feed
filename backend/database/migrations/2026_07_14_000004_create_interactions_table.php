<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;
use Illuminate\Support\Facades\DB;

return new class extends Migration
{
    /**
     * Run the migrations.
     */
    public function up(): void
    {
        Schema::create('interactions', function (Blueprint $table) {
            $table->id();
            $table->foreignId('user_id')
                ->constrained('users')
                ->cascadeOnDelete();
            $table->foreignId('post_id')
                ->constrained('posts')
                ->cascadeOnDelete();
            $table->string('interaction_type');
            $table->timestamps();

            // Common feed/read queries: "all interactions for a post" and
            // "did this user interact with this post".
            $table->index(['post_id', 'interaction_type']);
            $table->index(['user_id', 'post_id']);
        });

        // Enforce allowed values at the database level without using a
        // native Postgres ENUM type. Postgres enums are difficult to modify
        // later (adding a value requires ALTER TYPE outside a transaction
        // block), which conflicts with the fast-iteration needs of this
        // project. A string column + CHECK constraint gives the same data
        // integrity guarantee while staying trivially alterable via a future
        // migration.
        DB::statement("ALTER TABLE interactions ADD CONSTRAINT interactions_type_check CHECK (interaction_type IN ('VIEW', 'REACTION', 'REPLY'))");
    }

    /**
     * Reverse the migrations.
     */
    public function down(): void
    {
        Schema::dropIfExists('interactions');
    }
};