s=open('index.html').read();i=s.rindex('}\n</script>');open('_t.html','w').write(s[:i]+'window.__e=s=>eval(s);\n'+s[i:])
