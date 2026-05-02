from rich.console import Console
from rich.progress import Progress, BarColumn, TextColumn, TaskProgressColumn

from youtube_api import fetch_playlist_videos
from downloader import download_audio

console = Console()


def main():
    # --- Fetch playlist ---
    with console.status("[bold cyan]Fetching playlist...[/]", spinner="dots"):
        videos = fetch_playlist_videos()

    total = len(videos)
    available = [v for v in videos if v["available"]]
    skipped = total - len(available)

    console.print(f"\n[bold green]Found {total} videos[/] ({skipped} unavailable)\n")

    # --- Download each video ---
    succeeded, failed = 0, 0

    with Progress(
        TextColumn("[bold]{task.fields[title]:.50}[/]"),
        BarColumn(),
        TaskProgressColumn(),
        console=console,
        transient=False,
    ) as progress:

        for i, video in enumerate(available, 1):
            label = f"[{i}/{len(available)}] {video['title']}"
            task = progress.add_task(label, total=100, title=label)

            def hook(d, task=task):
                if d["status"] == "downloading":
                    pct = d.get("_percent_str", "0%").strip().replace("%", "")
                    try:
                        progress.update(task, completed=float(pct))
                    except ValueError:
                        pass
                elif d["status"] == "finished":
                    progress.update(task, completed=100)

            ok = download_audio(video, hook)

            if ok:
                succeeded += 1
            else:
                failed += 1
                progress.update(task, description=f"[red]FAILED[/] {video['title']}")

    # --- Summary ---
    console.print()
    console.print(f"[bold green]✓ {succeeded} downloaded[/]", end="   ")
    if failed:
        console.print(f"[bold red]✗ {failed} failed[/]", end="")
    if skipped:
        console.print(f"   [dim]{skipped} skipped (unavailable)[/]", end="")
    console.print()


if __name__ == "__main__":
    main()
