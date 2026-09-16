// Project only the model-input copy. Stored comments and ownership checks keep
// their full records; non-null historical bindings remain available to the model.
export function commentsForPrompt(comments, taskId) {
  return comments.map(comment => {
    const source = { ...comment };
    delete source.authorAvatarUrl; // UI-only, not an attachment or body image.
    delete source.changeRevision; // Queue cursor uses the original records.
    if (source.taskId === taskId) delete source.taskId;
    for (const key of ['threadId', 'threadBinding', 'legacyLocalThreadId']) {
      if (source[key] == null) delete source[key];
    }
    if (source.threadId && source.legacyLocalThreadId === source.threadId) {
      delete source.legacyLocalThreadId;
    }
    return source;
  });
}
