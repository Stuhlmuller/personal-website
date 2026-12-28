#!/usr/bin/env ruby
require 'open3'

Jekyll::Hooks.register :posts, :post_init do |post|
  dates, status = Open3.capture2('git', '--literal-pathspecs', 'log', '-2', '--format=%ai', 'HEAD', '--', post.path)
  abort "Cannot read history for #{post.path}" unless status.success?
  post.data['last_modified_at'] = dates.lines.first if dates.lines.size > 1
end
