import feedparser

def get_medium_posts(username):
    # Medium RSS feed URL for any user
    feed_url = f"https://medium.com/feed/@{username}"
    
    # Parse the feed
    feed = feedparser.parse(feed_url)

    print(f"\nFetching posts from: @{username}\n")
    
    # Loop through the posts
    for entry in feed.entries:
        print(f"Title: {entry.title}")
        print(f"Link: {entry.link}")
        print(f"Published on: {entry.published}")
        print("-" * 60)

# Example usage
if __name__ == "__main__":
    # Change the username to any Medium account you like
    username = input("Enter Medium username (without @): ")
    get_medium_posts(username)
