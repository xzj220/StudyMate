export default function ThemeScript() {
  return (
    <script
      dangerouslySetInnerHTML={{
        __html: `(function(){try{var s=localStorage.getItem('deeptutor-theme');if(!s){s=window.matchMedia('(prefers-color-scheme:dark)').matches?'dark':'snow';localStorage.setItem('deeptutor-theme',s)}var d=document.documentElement;d.classList.remove('dark','theme-glass','theme-snow');if(s==='dark'){d.classList.add('dark')}else if(s==='glass'){d.classList.add('dark','theme-glass')}else if(s==='snow'){d.classList.add('theme-snow')}}catch(e){}})()`,
      }}
    />
  );
}
