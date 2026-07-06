# Djux App: Comments

Reusable comments for arbitrary content objects.

## Install

Add `comments` to `INSTALLED_APPS`, include `comments.urls`,
and run migrations.

```python
INSTALLED_APPS += ["comments"]
urlpatterns += [path("api/comments/", include("comments.urls"))]
```

## API

- `GET /api/comments/comments/` - list records
- `POST /api/comments/comments/` - create a record
- `GET /api/comments/comments/<slug>/` - retrieve a record
- `PUT/PATCH /api/comments/comments/<slug>/` - update a record
- `DELETE /api/comments/comments/<slug>/` - delete a record

The primary model is `GenericComment`. Records include `name`, `slug`,
`description`, `status`, and flexible JSON `metadata` fields.
