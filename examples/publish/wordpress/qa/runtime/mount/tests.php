<?php
function taza_has($s,$sub){return false!==strpos($s,$sub);}
function one( $series, $mode, $credit ){ return do_shortcode('[taza_index series="'.$series.'" mode="'.$mode.'" credit="'.$credit.'"]'); }
$requests=array();
add_filter('pre_http_request',static function($result,$args,$url)use(&$requests){$requests[]=$url;return new WP_Error('disabled');},1,3);
function local_only($out){return taza_has($out,'<figure') && !preg_match('~<a |<img |<iframe|https?:|<script~i',$out);}
$default=do_shortcode('[taza_index]');
expect(local_only($default),'default local only');
expect(local_only(one('supply','frame','none')),'default frame guard');
expect(!preg_match('~<(img|iframe) ~', one('costs','image','link')),'default image guard');
expect(!preg_match('~<(img|iframe) ~', one('affordability','frame','link')),'default frame guard');
expect(has_action('admin_init','TazaResearch\IndexCharts\register_options')!==false,'admin hook'); TazaResearch\IndexCharts\register_options();
expect(isset($GLOBALS['wp_registered_settings']['taza_index_charts_allow_media']),'settings registered');
wp_set_current_user(0);
ob_start(); TazaResearch\IndexCharts\settings_page();$anonymous=ob_get_clean();
expect(''===$anonymous,'admin permissions');
wp_set_current_user(1);
ob_start(); TazaResearch\IndexCharts\settings_page();$admin=ob_get_clean();
expect(taza_has($admin,'name="_wpnonce"') && taza_has($admin,'action="options.php"') && !taza_has($admin,'checked='),'nonce + option off');
foreach(array('yes','on','<script>',1,true,array('1'))as $bad){
 update_option('taza_index_charts_allow_media',$bad);expect('0'===get_option('taza_index_charts_allow_media'),'settings sanitizer');
}
update_option('taza_index_charts_allow_media','1');
expect(get_option('taza_index_charts_allow_media')==='1','enable opt in');
ob_start(); TazaResearch\IndexCharts\settings_page();$admin=ob_get_clean();
expect(taza_has($admin,'checked='),'checked after save');
note('PASS opt-in, admin permissions, settings nonce, sanitization and defaults');
foreach(array('pressure','costs','affordability','yield','supply')as $series){
 foreach(array('summary','image','frame')as $mode){
  foreach(array('none','text','link')as $credit){
   $out=one($series,$mode,$credit);
   $media=$mode!=='summary';
   expect(taza_has($out,'<figure'),'figure');
   expect(substr_count($out,'<img ')===intval($media&&$mode==='image'),'image');
   expect(substr_count($out,'<iframe ')===intval($media&&$mode==='frame'),'frame');
   expect(substr_count($out,'<a href=')===($credit==='link'?3:0),'credit links');
   expect(substr_count($out,'referrerpolicy="no-referrer"')===intval($media),'referrer');
   if($credit==='none')expect(!preg_match('~<a |<small>|<script|CC BY|NOTICE.md~i',$out),'no added credit');
   else expect(taza_has($out,'Taza Research') && taza_has($out,'CC BY 4.0') && taza_has($out,'NOTICE.md'),'retains credit');
   if ($credit==='none') expect(do_shortcode('[taza_index series="'.$series.'" mode="'.$mode.'"]')===$out,'omitting credit does not suppress media');
   $examples["$series-$mode-$credit"]=$out;
  }
 }
}
file_put_contents('/qa/'.DIST.'-output-'.get_bloginfo('version').'-'.PHP_VERSION.'.json',json_encode($examples,JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES));
note('PASS 45 mode / attribution combinations across five series');
foreach(array('series="x"','mode="other"','credit="off"','series="/pressure"','series="pressure#"','series="pressure?evil"') as $att)expect(do_shortcode('[taza_index '.$att.']')==='','invalid attribute '.$att);
expect(TazaResearch\IndexCharts\render(array('series'=>array('supply')))==='','invalid type');
$injected=do_shortcode('[taza_index mode="image" credit="link" src="https://example.org" onclick="bad()"]<script>bad()</script>[/taza_index]');
expect(!preg_match('/onclick|example\.org|<script/i',$injected),'unknown attributes and nested content');
$block='<!-- wp:shortcode -->[taza_index series="yield" mode="frame" credit="link"]<!-- /wp:shortcode -->';
$rendered=apply_filters('the_content',$block);
expect(taza_has($rendered,'dubai-net-yield-index/embed.html') && !taza_has($rendered,'[taza_index'),'core content filters');
$GLOBALS['wp_query']->is_feed=true; $feed=one('yield','frame','link');
expect(taza_has($feed,'<figcaption>') && !taza_has($feed,'<iframe'),'RSS');
$GLOBALS['wp_query']->is_feed=false;
expect(count($requests)===0,'unexpected HTTP requests '.implode(' ',$requests));
note('PASS invalid options, no arbitrary URLs, block rendering, RSS fallback and no WP HTTP calls');
update_option('taza_index_charts_allow_media','0');
expect(!taza_has(one('pressure','image','text'),'<img'),'revocation');
update_option('taza_index_charts_allow_media','1');
deactivate_plugins($p);
uninstall_plugin($p);
global $wpdb;
expect(!$wpdb->get_var("SELECT option_name FROM {$wpdb->options} WHERE option_name='taza_index_charts_allow_media'"),'setting retained');
note('PASS revoked permission, deactivation and uninstall');
