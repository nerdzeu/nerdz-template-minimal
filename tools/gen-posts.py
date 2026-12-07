#!/usr/bin/env python3
"""Generate the post templates (home/profile/project, list and single) from one source.

The five files share the same structure; keeping them generated avoids drift.
Run from the template root: python3 tools/gen-posts.py
DOM hooks used by js/default.js and js/home.js are preserved:
div#post{hpid}[data-type][data-hpid] (project posts: post{hpid}p, see SUFFIX_HOME) > .nerdz_from > .nerdz_date, span.pid, ul.topnav/ul.subnav,
.nerdz_message|.news > div:first + footer div, script lnk{hpid}, div#commentlist{hpid}.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

POST = '''<div id="post{$V.hpid_n}@S@" data-hpid="{$V.hpid_n}" data-type="@TYPE@">
    <script>var lnk{$V.hpid_n}@S@ = "/{$V.to4link_n}{$V.pid_n}";</script>
    <div class="nerdz_from">
        @FROM@
        <div class="nerdz_date">
            <span class="revisions">{if="$V.revisions_n > 0"}<span title="{$number_of_modifications}: {$V.revisions_n}" class="oldrev" data-refto="post{$V.hpid_n}@S@" data-revisions="{$V.revisions_n}" data-hpid="{$V.hpid_n}">&#9664;</span>{/if}</span>
            <time>{if="date('dmy',time()) != date('dmy', intval($V.timestamp_n))"}{$V.date_n}{else}{$V.time_n}{/if}</time>
            <span class="thumbs">
                <span class="sep">·</span>
                <span class='thumbs-counter{if="$V.thumbs_n > 0"} nerdz_thumbsNumPos{else}{if="$V.thumbs_n < 0"} nerdz_thumbsNumNeg{/if}{/if}'>{if="$V.thumbs_n > 0"}+{/if}{$V.thumbs_n}</span>
                <span class="nerdz_thumbs" data-refto="{$V.hpid_n}">
                    <a class='vote up{if="$V.uthumb_n == 1"} voted{/if}' title="+1">&#9650;</a>
                    <a class='vote down{if="$V.uthumb_n ==-1"} voted{/if}' title="-1">&#9660;</a>
                </span>
            </span>
            {if="$V.language_n != $mylang_n"}<img src="{$flagdir_n}{$V.language_n}.png#" alt="{$V.language_n}" title="{$V.language_n}" width="18" height="12" />{/if}
            <span class="{if="@CANMENU@"}pid{/if}"><a href="/{$V.to4link_n}{$V.pid_n}" class="post_link"{if="$V.closed_b"} style="color:var(--bad)" title="{$closed_post}"{/if}>#{$V.pid_n}</a></span>
        </div>
    </div>
    <div class="{if="$V.news_b"}news{else}nerdz_message{/if}">
        <div>
            @MENU@
            {$V.message_n}
        </div>
        <div class="post-actions">
            <a class="showcomments" data-hpid="{$V.hpid_n}" data-refto="commentlist{$V.hpid_n}@S@">{$comments} ({$V.postcomments_n})</a>
            {if="$V.canshowlock_b"}{if="$V.lock_b"}<img class="imglocked" data-hpid="{$V.hpid_n}" src="images/lock.svg" alt="{$recv_notify}" title="{$recv_notify}" width="30" height="30" />{else}<img class="imgunlocked" data-hpid="{$V.hpid_n}" src="images/unlock.svg" alt="{$not_recv_notify}" title="{$not_recv_notify}" width="30" height="30" />{/if}{/if}
            {if="$V.canshowlurk_b"}{if="$V.lurk_b"}<img class="unlurk" data-hpid="{$V.hpid_n}" src="images/unlurk.svg" alt="Unlurk" title="Unlurk" width="30" height="30" />{else}<img class="lurk" data-hpid="{$V.hpid_n}" src="images/lurk.svg" alt="Lurk" title="Lurk" width="30" height="30" />{/if}{/if}
            {if="$V.canshowbookmark_b"}{if="$V.bookmark_b"}<img class="unbookmark" data-hpid="{$V.hpid_n}" src="images/unbookmark.svg" alt="Unbookmark" title="Unbookmark" width="30" height="30" />{else}<img class="bookmark" data-hpid="{$V.hpid_n}" src="images/bookmark.svg" alt="Bookmark" title="Bookmark" width="30" height="30" />{/if}{/if}
        </div>
    </div>
    <div id="commentlist{$V.hpid_n}@S@"></div>
</div>
'''

MENU_ITEMS = '''{if="$V.canremovepost_b"}<li><a class="delpost" data-hpid="{$V.hpid_n}" data-refto="post{$V.hpid_n}@S@"><span class="rightarrow"></span>{$remove}</a></li>{/if}
                    {if="$V.caneditpost_b"}<li><a class="edit" data-hpid="{$V.hpid_n}" data-refto="post{$V.hpid_n}@S@"><span class="rightarrow"></span>{$edit}</a></li>{/if}
                    {if="$V.canclosepost_b"}<li><a class="{if="$V.closed_b"}open{else}close{/if}" data-hpid="{$V.hpid_n}" data-refto="post{$V.hpid_n}@S@ .pid"><span class="rightarrow"></span>{if="$V.closed_b"}{$open}{else}{$close}{/if}</a></li>{/if}'''

HIDE_ITEM = '''
                    <li><a class="hide" data-postid="post{$V.hpid_n}@S@"><span class="rightarrow"></span>{$hide}</a></li>'''


def menu(always):
    items = MENU_ITEMS + (HIDE_ITEM if always else '')
    block = '''<div class="postmenu">
            <ul class="topnav">
                <li>
                <a href="#" class="downarrow topright" aria-label="menu"></a>
                <ul class="subnav">
                    ''' + items + '''
                </ul>
                </li>
            </ul>
            </div>'''
    if always:
        return block
    return '{if="@CANMENU@"}' + block + '{/if}'


FROM_PROFILE = '<a href="/{$V.from4link_n}">{$V.from_n}</a>{if="$V.fromid_n != $V.toid_n"}<span class="arrow">→</span><a href="/{$V.to4link_n}">{$V.to_n}</a>{/if}'
FROM_PROJECT = '<a href="/{$V.from4link_n}">{$V.from_n}</a><span class="arrow">→</span><a href="/{$V.to4link_n}">{$V.to_n}</a>'
# home: news posts show only the destination (the news board) as a label
FROM_HOME = '{if="$V.news_b"}<a href="/{$V.to4link_n}">{$V.to_n}</a>{else}' + FROM_PROFILE + '{/if}'

CANMENU = '$V.canremovepost_b || $V.caneditpost_b || $V.canclosepost_b'


# Profile and project posts are numbered separately, so on home "post1" can be both.
# Project posts get a "p" suffix on every per-post id (post, commentlist, lnk) to keep them unique.
SUFFIX_HOME = '{if="$value.type_n == \'project\'"}p{/if}'


def render(type_, from_, menu_always, loop, suffix):
    s = POST.replace('@MENU@', menu(menu_always)).replace('@FROM@', from_).replace('@TYPE@', type_)
    s = s.replace('@S@', suffix)
    s = s.replace('@CANMENU@', CANMENU)
    s = s.replace('$V.', '$value.' if loop else '$')
    if loop:
        s = '{loop="list_a"}\n' + s + '{/loop}\n'
    return s


FILES = {
    'home/postlist.html': render('{$value.type_n}', FROM_HOME, True, True, SUFFIX_HOME),
    'profile/postlist.html': render('profile', FROM_PROFILE, False, True, ''),
    'profile/post.html': render('profile', FROM_PROFILE, False, False, ''),
    'project/postlist.html': render('project', FROM_PROJECT, False, True, 'p'),
    'project/post.html': render('project', FROM_PROJECT, False, False, 'p'),
}

if __name__ == '__main__':
    for path, content in FILES.items():
        # the '{$value.type_n}' placeholder must not be rewritten by the $V. substitution
        with open(os.path.join(ROOT, path), 'w') as f:
            f.write(content)
        print('wrote', path)
