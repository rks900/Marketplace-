export default function Post({ params }: { params: { slug: string } }) {
  return (
    <main className="mx-auto max-w-3xl px-6 py-16 prose">
      <h1>{params.slug.replace(/-/g, " ")}</h1>
      <p>Content is generated nightly by the worker and synced here. Replace this stub with an MDX loader or CMS.</p>
    </main>
  );
}
