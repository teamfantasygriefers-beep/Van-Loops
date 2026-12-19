sn=open('views_snippet.html').read().rstrip('\n')
assert sn.startswith('<style>\n.views{') and sn.endswith('</script>')
for f in ['page_template.html','site_template.html']:
    t=open(f).read(); a=t.index('<style>\n.views{'); b=t.index('</script>',a)
    # the snippet itself contains several </script>? find the end that matches snippet's length structure
    n=sn.count('</script>'); e=a
    for _ in range(n): e=t.index('</script>',e)+len('</script>')
    t=t[:a]+sn+t[e:]; open(f,'w').write(t)
print('ok')

ps=open('passport_snippet.html').read().rstrip('\n')
for f in ['page_template.html','site_template.html']:
    t=open(f).read(); a=t.index('<!--PASSPORT-->')+len('<!--PASSPORT-->'); b=t.index('<!--/PASSPORT-->')
    t=t[:a]+'\n'+ps+'\n'+t[b:]; open(f,'w').write(t)
print('passport ok')

pv=open('preview_snippet.html').read().rstrip('\n')
for f in ['page_template.html','site_template.html']:
    t=open(f).read(); a=t.index('<!--PREVIEW-->')+len('<!--PREVIEW-->'); b=t.index('<!--/PREVIEW-->')
    t=t[:a]+'\n'+pv+'\n'+t[b:]; open(f,'w').write(t)
print('preview ok')
