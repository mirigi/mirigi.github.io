# Sets page.last_modified_at from the date of the last git commit that touched
# the page's source file. jekyll-seo-tag emits it as "dateModified" in its
# JSON-LD and jekyll-sitemap as <lastmod>, which AI engines and search engines
# use as a freshness signal.
#
# Collection documents (features, customers) also get "date" from the commit
# that created the file. Without it Jekyll dates them to the build time, which
# jekyll-seo-tag would publish as "datePublished".
#
# Needs the full git history: the Pages workflow checks out with
# fetch-depth: 0, because a shallow clone would date every page to the last
# commit. Front-matter values are kept; files not yet committed (or a build
# without git) get no date.
require "open3"

module MirigiLastModified
  def self.git_dates(site, item, *args)
    stdout, status = Open3.capture2("git", "log", *args, "--format=%cI", "--", item.path,
                                    chdir: site.source)
    status.success? ? stdout.split("\n") : []
  end
end

Jekyll::Hooks.register :site, :post_read do |site|
  (site.pages + site.documents).each do |item|
    unless item.data["last_modified_at"]
      last = MirigiLastModified.git_dates(site, item, "-1").first
      item.data["last_modified_at"] = Time.parse(last) if last
    end

    next unless item.is_a?(Jekyll::Document) && !item.data["date"]

    first = MirigiLastModified.git_dates(site, item, "--follow", "--diff-filter=A").last
    item.data["date"] = Time.parse(first) if first
  rescue Errno::ENOENT
    break # git is not installed: leave every page undated
  end
end
